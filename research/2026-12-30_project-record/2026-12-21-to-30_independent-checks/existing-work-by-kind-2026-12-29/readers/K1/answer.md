# K1. Fast electron among parts that stand still in no order

Written before any paper was opened. Section 8 says what was read afterwards.
Marks: [P] = paper and pencil; [C] = own small program (still nets, energy levels, sums; nothing stepped in time; about 17 min of computing in all); [H] = by head; [M] = from memory.
Units: a push of size W on one voxel is written w = W/(hbar c/s). hbar c/s is 5.6e21 eV at s = 3.5e-29 m, 2.0e24 eV at 1e-31 m, 1.23e28 eV at 1.6e-35 m.

## 0. Short verdict
- "The parts stand still, in no order" does NOT by itself rule such a vacuum out for every s. Three things break the bare statement. (i) There is a rule of hopping, on any still orderless net of closed cells, for which a long electron wave feels exactly no push of the bad kinds. (ii) The unevenness may even out over distance. (iii) The distance flown grows as 1/s, so for any given push there is always an s small enough.
- WITH an ordinary electron (charge sitting on single voxels, own field of strength 1/137 carried by the same net down to one voxel, no tuning voxel by voxel, chance differences independent far apart) the Crab rules it out at 3.5e-29 m, at 1e-31 m and at the Planck length, by huge factors. The first allowed size is about 1e-53 m if the halves are tied at each part. If only the opposite push counts (halves apart) it is about 1e-44 to 1e-48 m, or 8e-52 m in my one strictly-apart design.
- The one bad kind that no in-place symmetry (charge mirror, time mirror, handedness) can forbid is the push that is opposite for the two halves. Only a mirror in space forbids it, and a net without order has no mirror at any place. That is the only part of the argument that hangs on "no order" itself.

## 1. What unevenness can do

**Facts used, checked [P].** 2.3 PeV: k = 1.166e22 /m, 1/k = 8.6e-23 m (at least 2.4e6 voxels long at s = 3.5e-29 m). In 112 microgauss = 1.12e-8 T the turning radius is r = E/(eBc) = 6.85e14 m and one circle is 4.3e15 m. The light it gives off uses up its energy in 1.37e7 s = 4.1e15 m of path, about one turn. An electric field no bigger than cB (3.36 V/m) needs at least 6.85e14 m of path to give 2.3e15 eV. A chance throw every l << r cuts the gain by about l/(3r) but not the loss, so 2.3 PeV could not be reached. My rule: **turning-away distance l >= r = 6.85e14 m** (right to a factor of about 3, so limits on w to a factor of about 2).
A much weaker rule that nobody can argue with: the light itself is made over a stretch mc/(eB) = 1.5e5 m, so l >= 1.5e5 m or there is no such light at all. It loosens every w of the level and weight kinds by 6.7e4.
LEP: k = 5.30e17 /m; one ring 2.67e4 m; beams were kept for hours, so about 3e12 m of path at least [M].

**Golden rule [P].** Independent chance pushes of rms W on volumes s^3; halves massless.
- Level kinds: 1/l_total = w^2 s k^2/(2 pi). The turning-away distance is **l = 3 pi/(w^2 s k^2)**.
- Weight kinds (flip the half, prefer backward): l = (3 pi/2)/(w^2 s k^2).
- Speed kinds (w = dc/c): l = 3 pi/(w^2 s^3 k^4).
- Kinds with two powers of k: l about 3 pi/(w^2 s^5 k^6).
So l goes as 1/(energy^2 * s), 1/(energy^4 * s^3), 1/(energy^6 * s^5), and always as 1/w^2. For a fixed w a finer net is always better. All of it is far inside the range where the golden rule holds (kl >> 1).
Energy: in 2.3 PeV, out 2.3 PeV, nothing stored, since the pattern is frozen. Only the direction changes. The momentum, up to 2E/c a time, is taken by the net. "Frozen for good" means that the net takes it without answering.

**Full list.** A wave with two halves and two spins has 16 kinds of push without a slope, and the same 16 again with a slope.

| # | kind | exact symmetry that forbids it | electron and positron | l grows as |
|---|---|---|---|---|
| 1 | level, alike for both halves (1) | charge mirror C, in place | opposite sign | 1/(w^2 s k^2) |
| 2 | level, opposite for the halves (gamma5) | ONLY mirror in space, at each place. C, time mirror T and handedness all allow it | alike | same |
| 3 | weight (beta) | handedness (halves strictly apart) | alike | same, factor 1/2 |
| 4 | mirror-odd weight (i beta gamma5) | handedness; also T; also mirror | alike | same, factor 1/2 |
| 5 | frozen sideways push, alike (alpha.A), 3 pieces | T; also C | opposite | same |
| 6 | frozen sideways push on spin (Sigma.b), 3 pieces | T | alike | same |
| 7 | magnet-like (beta Sigma.B), 3 pieces | handedness; C; T | opposite | same |
| 8 | electric-like (i beta alpha.E), 3 pieces | handedness; C | opposite | same |
| 9 | speed, alike, and speed by direction (alpha_a u_ab p_b) | none (only a rule special to the hop) | alike | 1/(w^2 s^3 k^4) |
| 10 | speed opposite for the halves (Sigma.p) | C; also mirror (C and mirror together allow it) | opposite: electron-left goes with positron-right | same as 9 |
| 11 | tilt (w.p, and gamma5 w.p) | T | alike | same as 9 |
| 12 | weight that grows with p^2 (beta p^2) | handedness | alike | 1/(w^2 s^5 k^6) |

"Alike/opposite" is about the sign of the push. At golden-rule order both fly equally far.
**Key statement [P, sure ~95%]:** of the symmetries that act in place, a still net can have exactly C, T and handedness. Together they kill 1, 3 to 8, 10, 11 and 12. What stays is number 2 (opposite level) and number 9 (speed). For one half taken alone it is even plainer: its only push without a slope is "level up or down", and no in-place symmetry of a single half forbids it.
[C] confirms it on drawn nets: with the electron's own field on, kinds 1, 4, 5 and 6 came out 1e-15 (zero) on every net; 2 and 3 did not; with halves strictly apart 3 was 1e-15 as well and 2 stayed.

## 2. How alike the voxels must be

Largest allowed w (units hbar c/s), rule l >= 6.85e14 m:

| kind | s = 3.5e-29 | 1e-31 | 1.6e-35 |
|---|---|---|---|
| level kinds (1, 2, 5, 6) | 1.7e-15 (= 9.6 MeV) | 3.2e-14 (= 63 GeV) | 2.5e-12 (= 3.1e16 eV) |
| weight kinds (3, 4, 7, 8) | 1.2e-15 | 2.2e-14 | 1.8e-12 |
| speed kinds (9 to 11), dc/c | 4.2e-9 | 2.7e-5 | 13, no limit |
| k^2 kinds | 1.0e-2 | none | none |
| level kinds, weak rule l >= 1.5e5 m | 1.1e-10 | 2.1e-9 | 1.7e-7 |

l at w = 1 (level): 2.0e-15 m, 6.9e-13 m, 4.3e-9 m.

LEP, level kinds: one ring: 4.9e-6, 9.2e-5, 7.3e-3; hours of beam (3e12 m): 4.6e-10, 8.6e-9, 6.8e-7. LEP is weaker by 1e5 or more, but it is an independent check at a quite different energy.

How small s must be for a given w:
- level: s <= 1.0e-58 m / w^2 (weight: half of that). w = 1: 1e-58 m; 1/137: 1.9e-54; 1e-4: 1e-50; 1e-6: 1e-46; 1e-8: 1e-42 m. With the weak rule multiply by 4.5e9.
- speed: s <= 9.1e-35 m / w^(2/3). w = 1: 9e-35 m; 1/137: 2.4e-33; 1e-4: 4e-32 m.

Side fact [P; that light of 1.1 PeV has been seen from the Crab is M]: light on the same net, 2000 parsec long, tests the speed kind harder than the electron does: dc/c <= 6e-11, 4e-7, 0.2 at the three sizes.

## 3. Can the bare hop be free of the worst kinds, exactly? Yes.

**Identity [P, C; sure ~99%].** Let the voxels be closed cells. The face between i and j has area vector A_ij, pointing from i to j. The areas of a closed cell add up to nothing: sum_j A_ij = 0, for every cell, however crooked. Take the hop
  H_ij = -(i hbar c/2) alpha.A_ij / sqrt(V_i V_j), and nothing on the site.
Then an even wave (sqrt(V_i) times any fixed spinor) gives exactly zero on every voxel. Because it is an exact state of the whole uneven net, ALL pushes without a slope (kinds 1 to 8) vanish to every order in the unevenness of the hop, not only on average.
- Second identity: summed over a closed box, the A_ij d_ij add up to exactly V times one. So the mean speed is exactly c and the uneven part of the speed is a pure "difference across a border". Its strength evens out as q^2 at long distance, and kind 9 drops to the k^6 s^5 class.
- Leftover: that class allows w about 1e-2 at 3.5e-29 m, while the uneven speed per voxel was 0.03 (evened) and 0.14 (raw) per direction pair. So at 3.5e-29 m, and only there, this simplest hop still falls short (l about 4e12 to 1e14 m; my front factor is rough). Cure [P, not built]: choose hop vectors b_ij with sum_j b_ij = 0 AND sum_j b_ij d_ij = 2 V_i times one at every voxel. That is 12 conditions per voxel against some 21 to 23 free numbers. At 1e-31 m and below there is no problem.
- The halves may even be tied at each part: add beta times (r/2) sum_j a_ij (psi_i - psi_j)/V_i. Its rows also add up to zero, so there is no random weight either. The even weight mc^2 can be put on exactly evenly, as m c^2 per unit volume.
- What it is not: a symmetry. It is a property of the rule, "hop in proportion to shared wall". A rule in which hops are drawn by chance, or go by distance, has w of order 0.1 to 1.

[C] nets of 216 voxels (points at random, and points evened out): sums of A zero to 2e-15; speed identity to 5e-16; H on the even wave to 1e-15. With the tie, the ladder of levels is right (4 zeros, then 24 levels within 4% of 2 pi/L; their spread is 0.3% on the evened and 1.5% on the raw net).

**Trap [C].** The hop alone, with halves strictly apart on every voxel, is useless. Of 432 levels 428 (evened net) lay below 1.26 hbar c/s, where 14 belong there. The unwanted extra waves, which in rows sit at the corners, are smeared here into a metal at zero energy. The electron would soak into it in a distance of about 80/(s k^2) [H], 4e-8 m at the Planck size. So "strictly apart in place" fails for another, known reason (extra partners). The ways round are the tie above, or halves told apart by a rule spread over a few voxels ("overlap"). I built the second one on random nets: the even wave is again an exact zero (1e-14), its handedness identity holds to 1e-15, no extra waves.

## 4. The electron's own field

**What to expect [P].** One light quantum given off and taken back within a voxel or so pushes the level by (1/137) x hbar c/s x (a number of order 1 that depends on the neighborhood). The identity of section 3 is for a free hop and is not kept. The symmetries are kept. So: kind 1: exactly zero if the net has C. Kinds 5, 6: zero by T. Kind 3: about 1/137 times the relative spread of the neighborhoods if the halves are tied. Kind 2: 1/137 times a mirror-odd number; the lowest mirror-odd number of a net is a triple product A1.(A2 x A3) along a path of three hops, so it is small. Kind 9: about 1/137 times a spread.

**Worked [C].** First order in 1/137, on Voronoi nets (cells = regions nearest to each point), tied hop, exact even wave, still field plus the full light waves of the same net (light with electric and magnetic energies on faces and edges; count of its zero modes right, 12 lowest levels at 0.96 to 0.98 of 2 pi/L on the evened net). w is taken from the sum over the whole box, divided by the root of the number of voxels.

| push, in units of (1/137) hbar c/s | raw random points | evened points (cell volumes spread 5%, like a set foam or packed balls) |
|---|---|---|
| weight (kind 3), halves tied | 0.65 (+-15%) | 0.18 (+-15%) |
| opposite level (kind 2) | 1.0e-3 (144 voxels), 1.6e-3 (64) | 5e-5 (144), 1.3e-4 (64), still falling with box size; long-distance value perhaps 1e-5 |
| opposite level, still-field part only | 3.4 to 5e-4 from 108 to 500 voxels: settled | 3e-5 (108), 2e-5 (144 and 256): not settled |
| opposite level, halves strictly apart (overlap; charge density cut to respect the halves), 64 voxels, still field only | 0.05 | 0.07 |
| weight, same strict net | 1e-15 | 1e-15 |
| speed (kind 9), still field only | 0.017 to 0.027 | 0.006 to 0.008 |
| level alike, sideways, spin, mirror-odd weight | 1e-15 | 1e-15 |

Mean of the opposite level: zero within chance, as it must be when left and right neighborhoods are equally common.
The mean weight push is about 7 to 8 x (1/137) hbar c/s. It must be cancelled by hand to get the tiny weight. The spread cannot be cancelled by one number.
Weak points: the opposite level in the second and third rows was worked on the TIED net and is used below as a stand-in for a net with the halves apart; the only direct number for halves apart is the strict row, and that one is larger. The strict row needs a "sign" that jumps where the unwanted waves were (smallest value 0.000 to 0.001), so 0.05 may be too large by a good factor and depends on box size. I would defend it only as "not smaller than the tied one". The speed row leaves out the light-wave part, which for the other kinds was 2 to 4 times the still part.

**In distance (Crab needs 6.85e14 m):**

| case | w | l at 3.5e-29 | 1e-31 | 1.6e-35 | largest s allowed |
|---|---|---|---|---|---|
| tied, weight, evened | 1.3e-3 | 6e-10 m | 2e-7 m | 1.3e-3 m | 3e-53 m |
| tied, weight, raw | 4.7e-3 | 4e-11 | 1.5e-8 | 1e-4 | 2e-54 |
| opposite level, raw | 7.3e-6 | 4e-5 | 1.3e-2 | 81 | 1.9e-48 |
| opposite level, evened (guess 1e-5) | 7e-8 | 0.4 | 130 | 8e5 | 2e-44 |
| opposite level, strict halves (0.05) | 3.6e-4 | 1.5e-8 | 5e-6 | 3e-2 | 8e-52 |
| speed (0.005 to 0.03, still part) | 4e-5 to 2e-4 | 3e5 to 9e6 | 1e13 to 4e14 | > 1e24 | 3 to 8e-32 m |

With the weak rule (1.5e5 m) every row still fails at 3.5e-29 and 1e-31 m except speed. At the Planck size the evened opposite level (8e5 m) and speed pass the weak rule; the rest fail.
Cross-check at LEP, Planck size, hours of beam (w <= 6.8e-7): the weight kind fails by 2000, the raw opposite kind by 10; the evened one passes.

**Does keeping the halves strictly apart take all the bad ones away? No.** It takes the weight kinds away exactly (1e-15). It leaves the opposite level, which is just as deadly per unit of w, and the speed kind. It does not make the opposite level smaller; in my one strict design it was larger.

**Does the sum of the mirror-odd number grow like the root of the number? [C]** I took one plain mirror-odd number per voxel, made from its face normals (it flips sign in a mirror to 1e-12). Nets of 3000 voxels, variance of the sum per voxel, divided by the single-voxel variance:
- raw points: boxes of 6, 14, 47, 111, 375 voxels: 0.96, 0.97, 0.92, 0.79, 0.83. At the longest waves 0.94.
- evened points: 1.03, 1.05, 0.98, 1.12, 1.24. Long waves about 1.0 (0.4 at the very longest, few samples).
- For comparison, the variance of the NUMBER of voxels in the same boxes of the evened net was only 0.11 to 0.20 per voxel, and at waves of 5 to 6 voxels its strength was down to 0.005 to 0.008.
So yes, root of the number, and evening out the PLACES does not even out the HANDEDNESS. The single handedness itself is about 180 times smaller on the evened net. The physical push (table above) behaves the same way on raw points. On evened points I can say "in proportion to its voxel spread, ratio 0.3 to 0.65 from 32 to 256 voxels" (one single net of 500 gave 0.1), but not that it has settled.
Rows shaken by delta (rms per direction, in units of s) [C]: opposite level (still part) 1.1e-6, 7.1e-6, 3.3e-5 at delta = 0.02, 0.05, 0.10, so about 3e-3 delta^2; weight about 4 delta^2 (all times 1/137 hbar c/s). Both begin at second order.

## 5. Does "still, no order" by itself rule it out?

**No.** Not for every s, and not even for one s. It takes these extra assumptions.

About the PROPERTY (still, no order):
P1. Still for good, judged by this electron's clock: no change within 1/(ck) = 2.9e-31 s.
P2. No mirror at any place, so handedness differs from voxel to voxel. This follows from "no order" in three dimensions for all practical purposes [sure ~90%].
P3. The chance differences are INDEPENDENT at long distance (the summed push grows as the root of the number). This does NOT follow from "no order". It is true of the nets I tried, it is the natural case, and it is an extra statement about the pattern.
P4. The mirror-odd difference is of ordinary size (not 1e-7 of ordinary).

About ONE DESIGN:
D1. The electron's charge sits on single voxels and its field reaches down to a voxel with strength about 1/137.
D2. No identity or symmetry kills the pushes once the field is on; no dial tuned voxel by voxel.
D3. The halves are tied at each part (then the weight kind, the worst, comes in) or the bare hop is an ordinary one without the identity (then w of order 0.1 to 1). Neither is needed for the verdict at Planck size, but they set its strength.
D4. The electron is one elementary wave on the net, single-voxel rule, ordinary quantum rules.
D5. s is not below the last column above. Nothing in the property fixes a smallest s.
D6. The Crab reading (2.3 PeV, 112 microgauss, about one turn), and the net at rest, or at least not rushing, relative to the Crab.

What each stage can say:
- Bare hop by chance (w about 0.1 to 1): out down to 1e-56 to 1e-58 m. This is a statement about one design, since section 3 gives a design with none of it.
- Tied halves, bare hop with the identity, own field on: out for s > about 3e-53 m.
- Halves apart, own field on: out for s > about 1e-44 (evened) to 1e-48 m (raw), taking the opposite push from the tied net; 8e-52 m with the strict design's own number.
- Bare identity, charge spread (section 6.4): NOT out at 1e-31 m or the Planck length; at 3.5e-29 m not out either if the hop also meets the second condition of section 3.
- Any design, s to zero: NOT out.
Right wording: "A still, orderless net whose handedness differs independently from place to place, with a point-charged electron whose field reaches down to single voxels, is ruled out at 3.5e-29 m, 1e-31 m and the Planck length, by 4 to 9 powers of ten in the push at the Planck length and more at the larger sizes." Wrong wording: "Still and orderless is ruled out."

## 6. Ways out

1. **Unevenness that evens out over distance.** Let the strength of the push at wave number q go as w^2 (qs)^n. Needed n (3.5e-29 / 1e-31 / 1.6e-35 m): for w = 1: 4.6 / 3.0 / 1.8; weight 1.3e-3: 3.8 / 2.4 / 1.4; opposite 7e-6: 3.0 / 1.9 / 1.0; opposite 7e-8: 2.4 / 1.4 / 0.7. So n = 2, the natural value when the push is a difference across borders, is enough at the Planck length and n = 4 nearly everywhere. Two catches: it is the PUSH (handedness, weight) that has to even out, not the places; I saw that evening the places leaves the handedness fully random. And it has to hold for the whole push, also second order, since a push that is even only at first order makes a random one of about w^2. No mechanism known to me. Possible in principle. Still "still, in no order": YES. This is the honest hole in the verdict.
2. **Parts that are each their own mirror image.** Balls are, and it does not help: the neighborhood counts, not the part. For the push to vanish every neighborhood must be its own mirror image out to the reach of the field, or cancel to 1e-12. That is rows, or nearly. It also leaves speed (rules out s above about 1e-31 to 1e-32 m) and, if the halves are tied, weight. "In no order": NO for the version that works.
3. **A very fine net.** Always works: 1e-44 to 1e-52 m (apart), 1e-53 m (tied). 9 to 18 powers of ten under the Planck length. Nothing in this sheet forbids it; what gravity does there is outside it. Keeps the words: YES. Cost: nothing that can be tested is left.
4. **An electron whose charge is spread over a, a >> s.** Only light longer than a takes part. Averaging gives w about (1/137) x 0.1 x (s/a)^(5/2) for the opposite kind [H]. Needed a/s: 4e4, 1.4e4, 2.4e3, that is a = 1.6e-24 m, 1.4e-27 m, 4e-32 m. All far below what experiments can see (about 1e-19 m [M]). It has to go with the identity hop of section 3, else speed pushes (which averaging does NOT reduce) still kill 3.5e-29 and 1e-31 m. Costs: a rule that reaches over 1e10 or more voxels and keeps charge exact, or an electron made of parts, whose own binding forces then face the same test at the voxel. Keeps the words: YES. In my view the most serious way out, since it asks nothing of the pattern. It is a design question, which shows that the verdict is about designs.
5. **One quantum state of many patterns that don't swap.** No help. If nothing turns pattern P into P', the electron runs in each separately; chances add, not amplitudes; the electron is thrown off in each just as before. If the patterns do turn into one another faster than 2.9e-31 s, amplitudes add and the chance pushes can average to zero, but then the parts do not stand still. So: either no way out or not "still". Sure ~95%.
6. **A dial on each voxel that is set so that its push is zero.** Works on paper (12 to 15 digits per voxel, 1/s^3 dials). By hand it is no explanation. As a mechanism (a helper field that relaxed once and froze): it would have to cancel exactly at long distance, not just lower the energy. I know of none. Keeps the words: YES, but the net is then even in the one respect that matters.
7. **A rule blind to the pattern** (physics exactly the same for every way of laying the parts, field included). Then the pattern is only a way of writing. The free hop can come close, as section 3 shows. With charge I know of no exact local one in 3+1 dimensions. Keeps the words formally, but "in no order" then says nothing about the world.
8. **A shift symmetry** (adding an even wave changes nothing): this is what the identity amounts to for a free electron. The charge breaks it. Not a way out for an electron; it might be for a neutral wave.
9. **Nearly in rows.** From the shaken rows: allowed shaking (opposite kind, light waves put in as a factor 2.5) delta <= 6e-6 s, 2.5e-5 s, 2.2e-4 s; with tied halves 9e-8, 4e-7, 4e-6 s. Nothing repeats exactly, but it is order. NO.
10. **Reading the Crab more loosely.** With the weak rule limits on w loosen by 7e4. It saves only the evened, halves-apart net at the Planck size, on its smallest reading (7e-8). Not enough elsewhere.
11. **Breaking C, T or handedness on purpose:** makes it worse, more kinds allowed.

Ranking as real holes: 4, 1, 3; then 6, 7. Not holes: 2, 5, 8, 9, 10, 11.

## 7. The same question to rows, and to moving parts

**(a) Still parts in neat rows.** Untouched. A repeating net lets a wave pass without any throw, own field included, to every order: momentum is kept up to steps of about 2 pi/s, 1e6 to 1e13 times larger than k. A handed row pattern has the same opposite push everywhere, which throws nobody off. What saved or killed the uneven net does not enter. What does enter is the number of mistakes. Allowed share of wrong voxels, opposite kind: 5e-20, 2e-17, 1e-13; tied weight kind: 7e-25, 2e-22, 1.5e-18. So rows must be nearly perfect: at 3.5e-29 m fewer than one flaw per 1e24 voxels, that is (1e8 voxels)^3. Rows have other tests (directions, equal speeds of light and electron) that this argument says nothing about.

**(b) Parts that move past each other all the time [H only].** The still argument does not carry over, in either direction.
- It uses "the same push is there again and again and gives back no energy". With moving parts neither holds.
- Slow motion does not help: anything slower than 2.9e-31 s per change is still for this electron, and the whole verdict applies.
- Fast but chance-like motion (stirred or warm) is far worse than still: the net can also hand over energy up to hbar over the change time, so many more end states open up; l falls to about s/w^2 or so and the electron heats up. Energy then comes from the net, which must be paid from somewhere for ever.
- Only motion in the net's lowest state (nothing to give) can help. Then the electron can lose but not gain; amplitudes of patterns add; if that state is the same everywhere and its own mirror image, the pushes average to exactly the same value everywhere and momentum is kept. That is a statement about the STATE, not about "moving".

**If somebody rules out the still one and leaves (b) open, this has to be said:**
1. (b) is open because this test does not reach it, not because it passed.
2. It must be the lowest state, the same everywhere, not a stirred or warm liquid, and must not itself freeze into a handed or uneven pattern.
3. Its changes must be faster than 2.9e-31 s at the Crab's energy, and the slow, long-distance part of the push must be below the same numbers as in section 2 (2.5e-12 at the Planck length).
4. It must have no shakes of its own slower than light that the electron can excite, or a 2.3 PeV electron loses its energy to them.
5. The own-field sum on a moving net has not been done here. Not known: whether the push really averages out, and whether charge and handedness survive.
6. Fairness: the still net also has ways out (6.1, 6.3, 6.4). One may not keep a wish open for (b) and closed for the still net.

## Sureness
- Golden-rule scalings, turning radius, limits in section 2: 97% (factor 2 in w).
- Table of kinds; opposite level not forbidden by anything in place: 95%.
- Identity for the bare hop: 99%.
- Own field gives a random weight of 0.2 to 0.6 of (1/137) hbar c/s on a tied net: 90% for the size, one hop rule tried.
- Opposite level about 1e-3 x (1/137) on raw nets: 85% within a factor of 3 for this design. On evened nets below 5e-5: 85%; that it stays above zero at long distance: 85% (from the geometry test and "nothing forbids it"), its value only within a factor of 10.
- Handedness adds up like the root of the number on ordinary orderless nets: 90%.
- Ordinary electron plus ordinary orderless still net out at the Planck length: 93%. With halves strictly apart and an evened net: 80%, since it hangs on that small number.
- "Still, no order" by itself does not rule out: 97%.

## 8. What was read afterwards (6 fetches; all through the fetch tool's summarizer, none read page by page by me)
- Crab paper, arXiv 2111.06545 (abstract and ar5iv text): summarizer quotes "for the 1.1 PeV photon, the energy of the parent electron is 2.3 PeV", B = 112 (+15, -13) microgauss, gain rate 0.16 of the greatest possible, size of the accelerator 0.025 to 0.1 parsec (7.7e14 to 3.1e15 m). This backs the rule used: my turning radius is 6.85e14 m, gain over r/0.16 = 4.3e15 m, loss over 4.1e15 m. So l >= 6.85e14 m is on the mild side. The 2.3 PeV is worked out from the 1.1 PeV light in a model; the 1.1 PeV light itself forces at least 1.1 PeV (limits on level kinds then loosen by 2 at the same l).
- Disordered three-dimensional two-half waves, arXiv 1602.02742: weak chance pushes matter less and less at low energy; level-alike and level-opposite can be treated together in the one-half form; besides the golden rule there are rare places with extra-strong pushes, whose effect is exponentially small for weak pushes. Agrees with sections 1 and 4 and with "for one half alone the two level kinds are one thing". For w of 1e-3 and less the rare places do not matter.
- Fermions on random lattices, arXiv hep-lat/9211022 and hep-lat/9307011: with the halves strictly apart in place, the unwanted extra waves come back as soon as an exactly gauge-invariant field is switched on. Agrees with the trap in section 3. They say that for FREE waves the random lattice suppresses the extra waves; my level count on standing three-dimensional nets shows many extra levels near zero energy already in the free case. The two may be compatible (they look at how the wave travels on average, I count levels). I did not settle it.
- arXiv 2611.05395 (extra waves removed by disorder): nothing used.
- Not found, though I searched by title only: a paper that states the evenness of the HANDEDNESS (rather than of the places) as the condition.
- From memory only: LEP beams kept for hours; electron smaller than about 1e-19 m; overlap construction.

Sources: [2111.06545](https://arxiv.org/abs/2111.06545), [ar5iv copy](https://ar5iv.labs.arxiv.org/html/2111.06545), [1602.02742](https://arxiv.org/pdf/1602.02742), [hep-lat/9211022](https://arxiv.org/pdf/hep-lat/9211022), [hep-lat/9307011](https://arxiv.org/pdf/hep-lat/9307011), [2611.05395](https://arxiv.org/pdf/2611.05395).

Nothing kept for the owner was touched: 1/137 was put in, not worked out; no weight was calculated; no size from gravity; no worked own-field sum on a moving net.
Programs and raw output (all in /home/user/audit57/run/K1): limits.py, extra.py (numbers); vnet.py, ferm.py, t1.py (nets, identities, levels); fock.py, fock2.py, fock3.py, trans.py, strict.py, speed.py (own field); geo.py (handedness); a?.txt to g?.txt, out_*.txt. The printouts of speed.py and of the first run of fock.py were not saved; their numbers are in section 4.
