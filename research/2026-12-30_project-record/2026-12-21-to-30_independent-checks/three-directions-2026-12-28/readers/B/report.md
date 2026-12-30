# Sheet B: does it last, and for whom?

## Answers in brief

1. **The price doesn't prefer three directions.** Exact example: voxels on a ring, number i touching i±1 … i±7. Every voxel has 14 neighbors, and the walls are the same mix as in Kelvin's foam (4 with 6 sides and 3 with 4 sides per voxel). So g-term and b-term are the same to the last digit, yet it is one long thread (distance about N/28). The two sums only count locally; they can't see a layout. What a price can do is (a) make the way out harder and (b), with b large, make *branching* threads dearer than a laid-out net. It can't make a long thin wrapped net dearer than a cube.
2. **Large g alone:** the mass of nets wins, not the foam. At 128 voxels I estimate about e^400 different nets (3 nats a voxel) that meet "14 neighbors each" as well as Kelvin's does. **Large b:** Kelvin's foam isn't even the cheapest laid-out net (6.87 a voxel; the dice reach 2.8 to 3.4 laid out, about 4.2 in threads).
3. **Two things let go, not one.** Kelvin's own pattern (who touched whom) dissolves everywhere at once; that time doesn't depend on size. The net stays "laid out" (average distance close to Kelvin's) for much longer, then buds threads.
4. **Size:** for small nets the time falls with the number of voxels (g = 0.7: 595,000 ± 266,000 rounds at 128, 75,500 at 250). From about 250 to 432 voxels on it is flat up to 1024. The choice of threshold (six of them) doesn't change that pattern.
5. **Weights at 128 voxels, g = 1:** threads outweigh the laid-out net by at least e^230 at b = 0 and at least e^45 at b = 0.2. The bound reaches zero near b = 0.29; above that I can't say from the bound. For b of about 2 the laid-out net should win (rough count, one side only).
6. **Universe-sized net:** needs a let-go rate below e^-531 per voxel and round. With g alone that means g of roughly 50 to 270 by wild extrapolation, and swaps then all but stop. The other way is to sit on the side of b where the laid-out net truly has the larger weight. Not shown for large nets.
7. **Proof:** missing on both sides. Even whether the number of such nets grows only exponentially is open in print.

What each answer rests on is said at the spot. "Own" = own computation.

## 0. Tools and checks

Own C++ program (`net.h`, `go.cpp`, others beside this file). 2-3 and 3-2 moves with half chance each. A seam is hit with chance 1/(2·corners), a given three-sided wall with chance 1/(2·corners); the acceptance carries the factor corners/(corners±1). Moves that would give two voxels a second wall, or a seam that exists already, are refused.

- Detailed balance checked against an exact list: all 2145 labelled 7-point spheres, written out by separate code, with all three terms switched on. Dice against exact: 0.00622/0.00617, 0.06906/0.06974, 0.31887/0.31898, 0.60585/0.60511 for 11, 12, 13, 14 corners; chi²/cell = 1.08 over 1725 cells.
- End nets were rebuilt from scratch and tested: closed, no doubles, every voxel's surroundings a sphere. All passed.
- **The well.** The sheet leaves e open. I used e·N = 5.12 (e = 0.04 at 128 voxels, 0.005 at 1024), so that the pull per voxel is the same at all sizes. This matters: at 128 voxels and g = 0.5 the net let go after 73,000 rounds with e = 0.04, but after about 8,000 to 15,000 rounds with e = 0.01 (3 seeds, a slightly different mark). With one fixed e for all sizes, size and stiffness of the well get mixed up.

## 1. Which state should win?

**Exact, checked by program for 15, 16, 54, 128, 432, 1024 voxels.** Take Kelvin's rule and wrap it by any lattice. The local count stays the same as long as the net stays a proper one.

| net | voxels | sum (n-14)² | b-sum a voxel | average distance |
|---|---|---|---|---|
| Kelvin 8x8x8 | 1024 | 0 | 6.8675 | 4.99 |
| Kelvin 32x4x4 | 1024 | 0 | 6.8675 | 9.34 |
| ring (i touches i±1…±7) | 1024 | 0 | 6.8675 | 37.0 |

The ring's corners are {i, i+a, i+a+b, i+7} with a, b, c = 1, 2, 4 in any order. This is a general argument: for ANY periodic net laid out in three directions there is a long thin net with exactly the same S per voxel (wrap it short in two directions, long in the third). So the lowest price of threads is never above the lowest price of periodic three-direction nets.

These threads are thin 3-tori, not branching ones. For **branching** threads (tubes with a sphere as cross-section):
- g-term: I did NOT find one with all voxels exactly at 14. Slow cooling at 128 voxels got to sum (n-14)² = 6 (at most six voxels off). That is no proof they can't exist. In equilibrium at g = 5 the sum is 0.059 a voxel and still falling.
- At equal g, threads meet the g-term slightly *better* than the laid-out net (g = 1, b = 0: 0.55 against 0.76 a voxel).
- b-term: here they are worse. At g = 1, b = 1: about 4.2 a voxel for threads, 2.8 to 3.0 laid out (one or two runs each).

**Lower limit of the b-term (exact):** with 14 neighbors on average the walls have 36/7 = 5.143 sides on average, so the b-sum is at least 0.868 a voxel, reached only if all walls have 5 or 6 sides. I don't know a net that does.

**Large g, b = 0 (own estimate).** Threads win by sheer number. I counted nets of the 3-torus absolutely, by growing from the 15-voxel ring (120 symmetries, counted) to 128 voxels with the 1-4 move and then carrying the settings to g = 1:
- ln(total weight) at 128 voxels, g = 1, b = 0: 497 to 520 (two runs, each forth and back; the spread comes from a jump near g = 0.03).
- Carried on to g = 5 with the tail estimated: about 400, that is about 3 nats a voxel, for nets with all voxels at 14. This assumes the dice still sampled well at g = 5, where few swaps pass.
- Kelvin's net alone: ln weight -8.7 (6144 symmetries, from memory). With all small wobbles round it perhaps +70 to +100. So it is outweighed by some e^400.

**Large b.** Kelvin's foam loses to other laid-out nets. Started from Kelvin at g = 1, b = 0.5 the b-sum drops from 6.87 to about 3.3 within 12,000 rounds while 86 to 90% of the first walls stay (686 voxels, 1 seed; 128 voxels, 2 seeds: 3.0 after 300,000 rounds). That fits a known foam with four-, five- and six-sided walls (2.87 a voxel; from memory, not checked).

**So:** a price of this kind makes the way out harder. It prefers "not branching" when b is large, and never "three long directions" over "one long direction".

Direct test (own, 1024 voxels, 60,000 rounds, 1 seed each): started as 8x8x8 and as 32x4x4, both keep their shape, with the same price within noise.

| setting | start | b-sum | g-sum | distance |
|---|---|---|---|---|
| g=1, b=0.2 | 8x8x8 | 4.28 | 0.604 | 4.46 |
| g=1, b=0.2 | 16x8x4 | 4.28 | 0.619 | 5.50 |
| g=1, b=0.2 | 32x4x4 | 4.29 | 0.613 | 8.79 |
| g=0.5, b=0.1 | 8x8x8 | 5.51 | 1.320 | 4.43 |
| g=0.5, b=0.1 | 32x4x4 | 5.51 | 1.317 | 8.30 |

At g = 0.5, b = 0.1 more than 90% of the first walls were gone, and the shape was still there. The three directions come from how the net was wrapped at the start, not from the price.

Second direct test (own, 432 voxels, 100,000 rounds, 1 seed each): a net *grown* voxel by voxel without a layout, at the same setting, does not become a foam. It goes to threads, while the laid-out one stays.

| setting | laid-out start, end distance | grown start, end distance |
|---|---|---|
| g=1, b=0.2 | 3.44 | 3.60 at start, 6.09 at end |
| g=0.5, b=0.1 | 3.40 | 8.21 |

**In print.** Every closed orientable 3-manifold has a net in which all walls have 4, 5 or 6 sides ([Brady, McCammond, Meier](https://www.ams.org/journals/proc/2004-132-01/S0002-9939-03-06981-8/home.html), abstract seen), and one built from only five kinds of surroundings of a point ([Cooper, Thurston](https://web.math.ucsb.edu/%7Ecooper/3.pdf), abstract and theorem 1 seen). So local rules of this sort don't fix the overall form. For nets with another price on the number of corners at a voxel (its logarithm, not a square round 14), see [hep-lat/9712011](https://ar5iv.labs.arxiv.org/html/hep-lat/9712011): crumpled and branched state with a first-order jump, and a line of jumps that seems to end for a strong price (read through a summarizing reader, not word for word). I found no paper with the square price round 14; that rests on three searches only.

## 2. How the time should depend on size and g (argument)

Say a seed of the new state appears with rate J per voxel and round, and its front moves v voxels a round.
- **Middle sizes:** the first seed decides. Time = 1/(J·N) plus the time to spread. Falls like 1/N.
- **Large nets:** many seeds at once. Time ~ (J·v³)^(-1/4), no size in it. The change-over is at N ~ (v/J)^(3/4). For the lattice magnet this is proven: [arXiv 1102.1741](https://ar5iv.labs.arxiv.org/html/1102.1741) gives the exponent (sum of the droplet costs)/(d+1), and one droplet against many depending on box size (abstract and theorems seen through the reader).
- **Too small nets:** the critical seed doesn't fit, or the rest can't pay for it. The whole net must go over together; the barrier then depends on N, and the time can be much longer than 1/N says.
- **g:** time ~ exp(k·g) while the barrier is a fixed number of misfits, k = misfits on top of the pass. The first swap out of a perfect net always costs 2g + 14.80b (exact, all 1536 seams of Kelvin's net alike). If both states can meet the g-term, the *extra* barrier may stop growing with g, and what is left is only the slowing of the swaps themselves. Then g doesn't protect the foam, it slows the clock.
- **b:** near the b where both weights are equal, the barrier grows without the swaps slowing much. That is real protection.

## 3. Test: time until the net lets go (own)

**How decided.** Two marks, each with three thresholds: (A) b-sum per voxel, averaged over 10 looks (100 rounds), above 11 / 13 / 15 (laid out: 7 to 8; threads: 15 to 20); (B) average distance above 1.25 / 1.5 / 1.75 times the start. Looks every 10 rounds (A) or 100 rounds (B). Mean ± scatter between seeds, in rounds; b = 0.

| g | voxels | seeds | b-sum > 11 | > 13 | > 15 | distance > 1.25x | > 1.5x |
|---|---|---|---|---|---|---|---|
| 0.3 | 128 | 8 | 19,600 ± 11,800 | 22,900 ± 11,600 | 28,800 ± 12,200 | 19,200 ± 11,900 | 23,200 ± 11,500 |
| 0.3 | 250 | 8 | 14,300 ± 2,000 | 17,100 ± 2,400 | 22,000 ± 3,200 | 14,500 ± 2,900 | 17,000 ± 3,200 |
| 0.3 | 432 | 8 | 16,700 ± 1,400 | 19,600 ± 1,800 | 23,100 ± 2,900 | 16,700 ± 1,700 | 18,900 ± 1,300 |
| 0.3 | 686 | 8 | 16,100 ± 1,100 | 19,600 ± 1,700 | 22,500 ± 2,000 | 17,000 ± 1,500 | 19,100 ± 1,400 |
| 0.3 | 1024 | 8 | 17,000 ± 1,700 | 20,400 ± 2,400 | 23,600 ± 3,300 | 18,300 ± 2,900 | 20,600 ± 3,600 |
| 0.5 | 128 | 10 | 67,000 ± 31,600 | 73,000 ± 31,500 | 81,100 ± 31,100 | 62,000 ± 33,300 | 72,800 ± 30,700 |
| 0.5 | 250 | 10 | 33,800 ± 11,700 | 42,400 ± 14,200 | 55,400 ± 14,000 | 30,100 ± 10,400 | 36,000 ± 13,700 |
| 0.5 | 432 | 10 | 34,500 ± 3,500 | 40,300 ± 5,500 | 48,900 ± 5,600 | 30,800 ± 2,800 | 34,800 ± 3,200 |
| 0.5 | 686 | 10 | 32,800 ± 3,400 | 39,500 ± 2,400 | 46,100 ± 5,200 | 28,400 ± 4,400 | 34,400 ± 3,800 |
| 0.5 | 1024 | 10 | 36,500 ± 4,900 | 43,000 ± 5,300 | 49,500 ± 5,600 | 32,500 ± 6,600 | 37,200 ± 7,200 |
| 0.7 | 128 | 10, only 5 let go in 400,000 | | 595,000 ± 266,000 (total time / events) | | | |
| 0.7 | 250 | 10 | 59,300 ± 12,600 | 75,500 ± 15,300 | 92,400 ± 16,000 | 49,900 ± 13,400 | 59,000 ± 13,800 |
| 0.7 | 432 | 10 | 54,300 ± 12,400 | 65,400 ± 13,400 | 80,600 ± 14,400 | 43,800 ± 10,500 | 49,800 ± 12,400 |
| 0.7 | 686 | 10 | 60,300 ± 8,200 | 73,000 ± 9,900 | 80,900 ± 10,800 | 47,900 ± 11,700 | 54,900 ± 10,900 |
| 0.7 | 1024 | 8 | 59,000 ± 6,200 | 68,300 ± 7,800 | 80,000 ± 9,500 | 50,300 ± 6,600 | 55,800 ± 7,800 |

Third setting with b > 0:

| g=0.5, b=0.03 | seeds | b-sum > 11 | > 13 | > 15 | distance > 1.25x | > 1.5x |
|---|---|---|---|---|---|---|
| 128 | 8, 7 let go in 300,000 | | 201,000 ± 76,000 (total time / events) | | | |
| 250 | 8 | 60,200 ± 23,400 | 78,100 ± 22,200 | 104,100 ± 23,600 | 45,100 ± 19,500 | 58,000 ± 23,400 |
| 432 | 8 | 61,000 ± 8,900 | 72,500 ± 12,700 | 92,800 ± 13,100 | 46,800 ± 9,000 | 52,400 ± 9,600 |
| 686 | 8 | 52,700 ± 6,300 | 63,300 ± 8,600 | 78,200 ± 8,800 | 42,100 ± 6,200 | 49,100 ± 7,300 |

**What it says**
- **Threshold:** every column gives the same picture: 128 slow and widely scattered, 432 and up equal within scatter. The threshold shifts all sizes alike (by 20 to 70%).
- **Size:** fall from 128 to 250, then flat. The scatter shrinks too (at g = 0.5 from 43% to about 12%), as it should when many seeds act at once. The clean 1/N stretch is too short to be seen here. From 128 to 250 the mean falls by 1.3 (g = 0.3), 1.7 (g = 0.5), 2.6 (g = 0.5, b = 0.03) and 8 (g = 0.7, with a wide error: 5 events). 1/N alone gives 2, so at the firmer settings 128 looks "too small" in the sense of part 2.
- **g:** b-sum > 13, from g = 0.3 to 0.5 to 0.7. At 432 and more: x2.1, then x1.7 (exponent about 3.6, then 2.6 per unit of g). At 128: x3.2, then x8 (5.8, then 10.5). So the rise is steep only for the small net. Part of it is plain slowing: accepted swaps per try fall from 0.025 to 0.020.
- **g = 1, b = 0**, 128 voxels: 3 seeds, 300,000 rounds each, none let go to threads.

**Kelvin's own pattern goes first.** Rounds until half of the first walls are gone:

| g (b = 0) | 0.3 | 0.5 | 0.7 | 1 | 1.5 | 2 | 2.5 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|---|
| 128 voxels | 1,630 | 2,350 | 3,470 | 4,920 | 11,600 | 19,700 | 44,400 | 108,000 | > 300,000 |
| 686 voxels | 1,630 | 2,410 | 3,280 | 5,180 | – | 19,950 | – | > 60,000 | – |
| 1024 voxels | 1,660 | 2,390 | 3,280 | – | – | – | – | – | – |

(3 seeds at 128 and 2 at 686 for g ≥ 1; scatter 3 to 18%.) No dependence on size, no waiting time: it isn't a change that starts at one spot. It rises by 1.1 to 1.8 per unit of g, and most steeply at the end. With b: g = 1 and b = 0.1, 0.2, 0.3 give 13,000, 39,000, 122,000.

**Directions by count**, size to size (128 → 432 → 1024): Kelvin 2.99, 2.99; laid out at g = 1, b = 0.2 with the pattern half gone: 3.2, 3.3 (1 seed each). Just after letting go, 128 → 1024: 2.4 (g = 0.3) and 1.8 (g = 0.5); these nets were still changing, so don't lean on them.

## 4. Which has the larger weight? 128 voxels, e = 0.04 (own)

**First try, windows along the b-sum (g = 1, b = 0), forth and back: failed as a two-way method.** Going back, threads were squeezed to a b-sum of 7 a voxel without turning into a laid-out net. The b-sum isn't a good road.

**Second try: a road through soft settings.**
1. Tempering in b at g = 0.05 (16 settings, nets swapped between them, both starts). Here the state does change, but rarely (4 and 5 changes in two runs, and no net went the whole line and back). ln Z(b=0.29) - ln Z(b=0.15) = -145.5 and -151.2 in two runs.
2. From there carry threads up to g = 1, and carry the laid-out net from g = 1 down to 0.05.

The laid-out net falls apart on the way down (near g = 0.1), so this isn't a reversible road. But the work done gives a **one-sided bound**: ln(threads / laid out) is at least

| b (g = 1) | 0 | 0.05 | 0.1 | 0.15 | 0.2 | 0.25 | 0.29 | 0.35 | 0.5 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|
| at least | 233 to 243 | 169 to 179 | 120 to 131 | 79 to 90 | 45 to 55 | 16 to 26 | -3 to 7 | -28 to -17 | -71 to -61 | -163 to -152 |

(Range over 2 tempering runs x 2 downward runs.)

- **How far to trust it:** the sign for b ≤ 0.2 is firm unless the tempering is off by more than 40; the two runs differ by 6. The numbers are bounds, not values. Above b = 0.29 the bound says nothing.
- **Other side:** at g = 1, b = 1 a typical laid-out net met by the dice has S of about 3.2 a voxel, so this one net alone has a weight of about e^-410, while the threads together have about e^-352 (absolute count of part 1 carried on). At b = 2 the same reckoning gives about e^-760 for one net against about e^-860 for the threads. So the laid-out side should win there. The balance then lies somewhere between b = 0.29 and about 2 at g = 1. Weak spot: at large b the dice hardly move, so the thread figure may be too low.
- "Laid out" at 128 voxels includes other laid-out patterns and long thin ones. Kelvin's own pattern loses everywhere I looked.
- For g = 1, b = 0.2 this means: the laid-out net stayed for 100,000 rounds although threads weigh at least e^45 more. Lasting is not the same as winning.

## 5. A net as large as the seen universe

(3e173 to 1e174 voxels) x (1e57 beats): ln(N·T) = 531. Taking one round = one beat (my assumption), the rate of fatal seeds per voxel and round must be below e^-531. Since the age is about the time light needs to cross, asking only that *our* spot isn't overrun gives nearly the same number.

From the runs, J at g = 0.7, b = 0 is about 1/(128 x 595,000) = 1.3e-8 = e^-18. The missing factor is e^-513.

| assumption | g needed (b = 0) |
|---|---|
| steep rise of the 128-voxel net goes on (10.5 per unit) | about 50 |
| rise of the large nets goes on (2.5 per unit) | about 210 |
| only the swaps slow down, like e^(-2g) | about 270 |

This stretches a fit over g = 0.3 to 0.7 by a factor of 100. Take it as "tens to hundreds", no more.

**Swaps along the way.** Accepted per try (b = 0, 128 voxels): 0.0131, 0.0085, 0.0059, 0.0043, 0.0030, 0.0020 at g = 1, 1.5, 2, 2.5, 3, 3.5, falling like e^(-0.75g). From a perfect net a first swap costs 2g, so the fall lies between e^(-0.75g) and e^(-2g): at g = 50 a share of 1e-18 to 1e-43 per try, at g = 210 of 1e-70 to 1e-180. In the last case (g = 270, e^-2g) not even one swap would be expected in the whole history: it lasts because nothing happens. Kelvin's pattern would need this too, since it dissolves at the pace of single swaps.

**The other way: b.** At g = 1, b = 0.5 the swaps still go on, and the laid-out net may already be the winner. Past the balance point nothing needs to be frozen. Two gaps: the balance point is known only for 128 voxels and only as a range, and a thin wrapped net costs the same, so "three directions" would still be something the start handed down.

## 6. What a proof would need

**"Lasts for good" (the laid-out state is a true equilibrium state for ever larger nets):**
1. A bound on the number of nets: at most C^N with the price given. For 3-spheres this is open; ["Counting Triangulated 3-Spheres, Nuclei, and Polyhedra"](https://arxiv.org/pdf/2611.16518) (2026) says that no exponential upper bound is known for any of five equivalent classes (seen through the reader). A bound on neighbors alone doesn't give it. If the number grew faster than any C^N within the price, no fixed g and b could hold the foam.
2. A gap: every net that differs from a laid-out one over a region pays a surcharge that grows with the region's border, beating the count of such regions (the usual Peierls argument). For the g-term alone this is false: other nets pay nothing. For the b-term one must first find the cheapest net, and show it is laid out; not known to me.
3. A way to say "laid out" without a layout, e.g. how many voxels lie within r walls, for all r.
4. Something beyond the price that rules out long thin wrapped nets, since they tie exactly. For instance: fix the wrapping, or show that the time to change shape grows without bound.

**"Never lasts":** enough to show one kind of net with a larger weight per voxel, plus a road there with a barrier that doesn't grow with N. Then a finite rate per voxel follows, and large nets go in a time independent of size. My runs at g ≤ 0.7 look like that, with b = 0 and with b = 0.03. For large g and b = 0 the missing step is an all-14 branching thread with enough free choices (positive count per voxel) and a finite road from the foam into it. That looks like the easiest theorem here.

**Finite nets:** any finite net at finite g and b lets go some time if the moves connect all states; with the number of voxels fixed I haven't shown that 2-3 and 3-2 do so. "For good" only makes sense for ever larger nets, or as "longer than T".

## Not done, and slips

- No exact all-14 branching thread, neither found nor excluded.
- No reversible road between laid-out net and threads; the weights are one-sided bounds, at one size and one g. No tempering at 250 voxels or more.
- Let-go times only for g ≤ 0.7. The 1/N stretch wasn't resolved, seed rate and front speed weren't measured apart. The shape test and the grown start had one seed each.
- 1024 voxels at g = 0.7 has 8 seeds instead of 10; I stopped it to save time. b > 0 wasn't run at 1024.
- No other way of counting directions (random walk) was tried.
- Papers were read through a summarizing reader, not word for word.
- **Blindness slip:** my very first shell command started Python in the folder it had opened in (`/home/user/audit54/rerun/s`), and Python picked up a file `numbers.py` there and ran it. It printed about ten lines of somebody else's numbers: among others corners per wall for flat space 5.1043 with 13.397 neighbors, voxels x beats = 4.7e230, a line about 120 voxels for all-five-sided walls, and "flat (Kelvin) 3.5632131". I didn't open the file and used none of it; the product in part 5 comes from the sheet's own numbers. I also saw the command lines of other people's programs in the process list.
- For a few minutes three of my programs ran at once instead of two.

## Files

`net.h` (net and moves), `test.cpp` (exact check), `ring.cpp` (exact examples), `go.cpp` (let-go times, shape and grown starts; `prod1.out`, `prod2.out`, `prod3.out`, `order_*.out`, `shape_*.out`, `grown_vs_laid.out`), `grow.cpp` (absolute count; `grow128_*.out`), `grown.cpp` (grown start), `umb.cpp` (windows and pull; `umb_*.out`), `pt.cpp` (tempering; `ptD*.out`; `ptA.out` was too short, not used), `ti.cpp` (branches; `ti_*.out`), `bal.py` (balance), `ana1.py` (tables), `ann.cpp`, `annD.cpp` (cooling).
