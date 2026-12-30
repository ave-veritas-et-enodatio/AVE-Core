# K4: a chain that stands still and leans inward

Units: part width s = 1, long-wave speed = 1, hbar = 1 (so rates in c/s, energies in hbar c/s). W = "own rate" = rate seen riding with the stream, w = rate on the chain's clock (the conserved energy). Programs: run/K4/*.py (lib, q1, q2, lev, v1-v4, s1, s1b, s2, s3, strip, strip2, ferm, ferm2, sumrule, narrow, sink, cap3d, nums). No stepping in time anywhere. Sections 0-6 were worked and written before I read any paper, except the sink table (6C) and the last sum in 6A: also my own, but run while the first papers were being looked up. Section 7 says what I read.

## 0. Short answer
1. The core of the claim is RIGHT for lone rows with a finite number of parts and v > 1 inside: at every steady rate exactly all of the energy current comes back, |R| = 1 (found: off by < 1e-12), and it comes back soon: about 10 crossing times for 200 parts, about 0.11-0.14 s for a hole of 67.9 suns. The number of parts enters the time only through its logarithm.
2. "With a steep lean more comes back, and it grows" is RIGHT, but too mild. EVERY shape I tried with v > 1 over more than a handful of parts has growing levels, the gentle one too (rate 3.4e-4, i.e. e-fold about 15 crossing times, about 10 ms for 67.9 suns). Number of growing levels = number of negative-energy levels, every time I could count them.
3. "A lean isn't enough for a black hole" is too wide. What fails is "v goes above 1 on a finite, loss-free, standing net". A lean that climbs to 1 and STOPS there has a lowest state, no growing level, and holds long waves for a time ~ (r/c) x (parts)^(2/3).
4. Verdict: CLOSED as put (neat rows, v > 1 inside, finite, free waves). OPEN WITH CONDITIONS if the lean may not pass 1 (plus three directions or waves that act on each other), or if something inside rubs on the STREAM instead of on the parts (tested: that kills every growing level and nearly all of the return), or if the inside doesn't stand or doesn't end.

## 1. Waves of an even chain
Equations give (w + v sin k)^2 = 4 sin^2(k/2), so w = -v sin k +- 2|sin(k/2)|. Pace dw/dk = -v cos k +- cos(k/2) (sign of k). Energy of a wave = w x (a positive number) x sign(W), W = w + v sin k = +-2|sin(k/2)|. [exact; sure 99%]

v < 1, small w > 0: two waves only.
 - out: k = w/(1-v), pace 1-v, energy +. in: k = -w/(1+v), pace -(1+v), energy +.
v > 1, 0 < w < w_max(v): four waves.
 - in, +: k = -w/(1+v), pace -(1+v).
 - in, -: k = -w/(v-1), pace -(v-1). NEGATIVE energy (rides outward against the stream, is swept in).
 - OUT, +: near k* = +2 arccos(1/v), pace +(v - 1/v).
 - OUT, -: near -k*, pace +(v - 1/v), NEGATIVE energy.
 For w > w_max only the two + waves are left. w_max = 0.012, 0.033, 0.088, 0.306, 0.74, 1.68, 3.24 at v = 1.05, 1.1, 1.2, 1.5, 2, 3, 4.6.
 Example v = 1.5, w = 0.1: k = -0.040 (+, pace -2.50), -0.204 (-, -0.47), +1.794 (+, +0.96), -1.550 (-, +0.68).

How something gets out: the edge is one-way for LONG waves only. The lean acts through a difference between neighbors, so it pulls as v sin k, not v k: weaker for short waves, and turned round for k > pi/2 (a wave of k near pi runs OUT at pace v). At v = 1 exactly w = k^3/8, pace 1.5 w^(2/3) > 0: every wave with w > 0 has an outward pace at the edge. The wave falls in long, is turned short in the middle (k*), runs out, gets longer as v falls towards 1, and passes the edge as an ordinary long wave.
General reason (my strongest point): on a standing chain with links of finite reach the rate is a continuous function that comes back to itself round the ring of wave numbers. So at each rate as many waves run out as run in. No laying of a lean can make such a chain one-way. The only escape is that waves turn into growing ones at short lengths (see 3, one-sided laying), which is worse. [sure 97%]

For moderate k: w = (1-v)k + (v/6 - 1/24)k^3, so wherever v > 1/4 shorter waves run out FASTER than long ones. That is what beats the edge.

## 2. What share comes back, and when
Method: 2x2 elimination from part 0 outward at fixed w; ideal line with v = 0 joined at part 2000, v taken to 0 by a smooth cosine between parts 1000 and 2000 (a slow change of v doesn't reflect long waves; the answer is given from part 400 and back, the rest subtracted). Delay = d(phase)/dw.
Gentle shape (vmax 1.5):
 | w | |R| | delay from part 400 and back | by rays |
 | 0.01 | 1 | 2337 | 2405 |
 | 0.02 | 1 | 2083 | 2092 |
 | 0.05 | 1 | 1667 | 1669 |
 | 0.1 | 1 | 1344 | 1345 |
 | 0.2 | 1 | 1039 | 1040 |
 | 0.3 | 1 | 887 | 888 |
 | 0.5 | 1 | 737 | 738 |
 (|R| - 1 at most 8e-13 for all rates 0.0005-0.8.) Rays: in at 1+v, out by the short wave. Agreement of 0.1% says the wave really does make the trip through the middle. Below w ~ 0.01 the phase is broken up by growing levels (delay jumps, even negative), rays no longer apply.
Steep shape: |R| = 1 just as exactly; delay 880 (w=0.02), 480 (0.1), 557 (0.2), 604 (0.5) against 1954, 1236, 946, 665 by rays: the sharp end mixes + and - waves, and every growing level takes away from the delay.

Is "all" an identity? Yes, at a steady REAL rate. The chain answers a push f on its last part with motion chi f. No loss + finite store + steady => mean power taken = 0 => chi real => R = -(1 - chi(1/L - 1))/(1 - chi(L - 1)), L = e^ik, is a number over its own mirror number => |R| = 1. Holds for ANY v(x), any end, any laying, also with uneven springs. Needs:
 a. no loss (an energy that doesn't hang on time);
 b. one way out, and only + energy on the outside line (with M ways out only the TOTAL is 1);
 c. a finite number of parts (an endless inside is a second way out);
 d. waves that don't act on each other (otherwise energy still all returns in the end, but at other rates);
 e. a steady state that is reached. With growing levels this FAILS: |R| = 1 is then true of the formula but not of a pulse. A pulse's first return holds MORE than went in, the balance sits inside as negative energy, and returns keep coming, each bigger.
 The identity says nothing about WHEN. There is a second, nearly as strict rule for that: the delay averaged over the whole band 0 < w < 2 = pi x (parts - levels above the band - 2 x negative-energy levels). Tested, chain of 200 parts: v=0: 198.4; v capped at 1: 155.2 (198.4 - 43 = 155.4); capped at 1.5: 128.5 (127.4 expected); steep, edge at 60: 125.2 (124.4). So on average the return can't be later than about pi x parts x s/c. "Late" can only be had in narrow bands of rate or with many more levels per part. [sure 95%]

Growth of the time with the number of parts N inside (gentle, w N = 10, from 2N and back, in units N s/c): N=100: 6.73, 200: 8.35, 400: 9.95, 800: 11.5 (exact solving gives 6.71, 8.34, 9.94, 11.5), 1e4: 17.1, 1e5: 22.2, 1e6: 27.3. Law: +2.2 per e-fold of N (2.0 from the outer edge, whose slope is 1/(2N), and 0.2 from the inner one).

## 3. Growing levels
Method: eigenvalues of the closed chain with a soft absorber far outside as a first guess, then each level polished to 1e-8 on the exact condition "only outgoing wave on the ideal line"; checked by counting turns of the determinant (steep: 48 found, 48.00 counted). Edge at 200 unless said.
Steep: 48 growing levels, rates of growth 0.0016 (w = 0.001) ... 0.0026 (w = 0.091) ... 0.0051 (w = 0.48) ... fastest 0.0162 (w = 2.405). They sit in w = 0.001-2.4, i.e. all levels of negative energy. In space: a negative-energy wave shut in between the middle and the edge (it can't live outside); at each bounce at the middle it hands + energy to waves that leave. Energy: in 0, stored inside negative and falling, out positive and equal; the lean pays.
 At the end of an even chain (one + wave of energy 1 comes in; share out in + / out in -): v=4.6: w=0.02: 107/-106; w=0.1: 21.9/-20.9; w=0.3: 7.6/-6.6. v=1.5: 16.0/-15.0; 3.5/-2.5; 1.12/-0.12. v=1.1, w=0.02: 2.2/-1.2. With part 0 tied to a wall 2-20 times more. The surplus is about 2.1/w at v=4.6 and 0.31/w at v=1.5.

 | shape / ending | growing levels | fastest rate (at w) |
 | steep, free end | 48 | 0.0162 (2.41) |
 | steep, part 0 tied to a wall | 48 | 0.0197 (2.39) |
 | steep, last part 100x lighter to push | 48 | 0.0197 (2.43) |
 | steep, lean laid on parts, not links | 48 | 0.0158 (2.41) |
 | steep, lean on ONE part of each link (v d pi_left or pi_right) | 200 | 4.25 (0) |
 | steep, chain ends at part 150 (v=1.144) | 6 | 0.00109 (0.002) |
 | ends at 180 (v=1.05) | 1 | 0.00096 (0.003) |
 | ends at 190 (v=1.023), free or wall | 1 | 0.00062 (0) |
 | ends at 197 (v=1.006) | 0 | none; no negative direction |
 | gentle max 1.2 | 6 with rate >1e-6 | 0.00044 (0) |
 | gentle max 1.5 | 31 of 31 (7 above 1e-6) | 0.00034 (0); then 2.1e-4 at w=.0017, 9.7e-5 at .0048, 1.5e-5 at .013, 1.4e-6 at .022, ~1e-8 at .05-.3 |
 | gentle max 2 | 35 | 0.00067 (0) |
 | gentle max 3 | 40 (about all) | 0.0020 (0.69) |
 | gentle 1.5, inner fall over 10 / 120 parts | 26 / 17 above 1e-6 | 0.00086 (0) / 0.00026 (0.18) |
 | v=1.5 flat to part 0 | 43 | 0.0013 (0) |
 | flat 1.10 / 1.05 / 1.01 to part 0 | 25 / 18 / 4 | 5.8e-4 / 3.5e-4 / 2.2e-5 |
 | flat 1.00 or 0.98 to part 0; flat 1.00 then falling to 0 | 0 | none |
 | resistor that stands still at part 0, 0.3/1/3 (steep) | 48 | 0.028 / 0.047 / 0.073: FASTER |
 So: the ending changes the rate by a factor of a few, never the fact. A standing loss at the middle makes it worse (it takes + energy from a wave whose energy is negative, so the wave gets bigger).
 In the gentle shape the rates fall as exp(-248 w); 2 pi/(slope of v at the INNER edge, 0.025) = 251. So the pump there is the place near part 40 where v passes 1 again going in; the small floor of ~1e-8 I put down to the kinks in v(x) (guess, not tested).
 The laying: "sym" and "on parts" agree. Laid on one part of a link: w = -v sin k +- 2|sin(k/2)| sqrt(1 - v^2 sin^2(k/2)): even an even chain boils at once for v > 1 at short waves, rate up to 2 sqrt(v^2-1) (found 0.5-0.7 of that).
Number of parts (steep/gentle): rate x parts, fastest: steep 2.4, 2.9, 3.25 at 50, 100, 200 parts; lowest level 0.35, 0.33, 0.32. Gentle 0.15, 0.067, 0.068. So the growth time is a fixed number of crossing times, NOT longer for more parts.
When is there no growing level? When the energy form has no negative direction. Count of negative directions = (1/pi) x sum over inside parts of 2 arccos(1/v) (steep 95.9 vs 96 found; gentle 1.5: 60.7 vs 61; 1.2: 46.8 vs 47; 3.0: 79.0 vs 79). It is 0 only if the row stops within about N^(1/3) parts behind the edge.
Several rows side by side (12 rows, edge at 30, gentle max 2): neat: 9 growing, fastest 0.0149, sum of rates 0.043; springs inside uneven by 20%: 11, 0.0052, 0.017; by 50%: 12, 0.018, 0.143. With v capped at 1: none, however uneven the cross springs.
[sure 97% of growth for v > 1 with free boson waves; 90% that EVERY negative level below the band top grows, apart from accidental exact decoupling]

## 4. Lowest state
Energy per wave number: (|pi|^2 + 4 sin^2(k/2)|phi|^2)/2 + v sin k Im(..). It is >= 0 for all k exactly when v|cos(k/2)| <= 1 for all k, i.e. v <= 1. For v > 1 all |k| < k* have directions downhill without end. So for boson waves: NO LOWEST STATE for v > 1 (sure 99%; numbers of downhill directions above). v = 1 is the last lean that has one.
What it means for the vacuum:
 a. If no levels grow (neat even stretch without ends): a quiet state exists, but it is not the lowest; pairs (+ energy, - energy) cost nothing. It lasts only because nothing couples them.
 b. With an end or an inner edge: the couplings of section 3. Growing levels are upside-down springs: no steady quantum state at all; spreads grow as e^(2 x rate x t). From the zero-point jitter alone. The first pass already pays out: at an end with v = 4.6, energy current out in pairs, one row = 0.51 hbar c^2/s^2; with v = 1.5: 0.0098 (integral of w x surplus/2pi). For s = 1e-35 m (an example, not a claim) 5e52 W and 9e50 W; for s = 1e-27 m 5e36 W. A hole of 67.9 suns has 1.2e49 J.
 c. With waves that act on each other: the vacuum burns by itself. On a standing net wave number is kept only up to 2 pi. n waves of + own rate with k = 2pi/n each have total w = 0 when v = 1/cos(pi/n): v = 2 for 3 waves, 1.414 for 4, 1.236 for 5, 1.155 for 6, 1.035 for 12. Above this "nothing -> n waves" is allowed. On a net that FALLS with the stream this is forbidden (own rates are then kept and all positive). This is the sharpest difference between standing and falling nets. Allowed strength: for the pay-out to stay under 1.2e49 J in 1e10 years with s = 1e-35 m, the chance per part per tick must be below about 1e-143. I.e. nil.
Electrons (exclusion): a chain with the same waves (two half-steps per part, hop i, lean = a hop of v/2 over two places): the matrix is hermitian, so all levels are real for any v: NOTHING GROWS, and there IS a lowest state: fill all w < 0. Energy per part -1.273 (v <= 1), -1.379 (v = 1.5), -2.122 (v = 3). All of it still comes back: |R| = 1 within 1e-14, delay 1229 (rays 1229) at w = 0.1, gentle.
 But the lowest state is not the falling observer's vacuum: the inside has whole open sheets of levels at w = 0 (a metal). The sea filled to W = 0 lies above it by 2(v-1)^2/(pi v) per part and row: 0.106 at v=1.5, 0.85 at v=3 (checked by sum). In three directions (cubic net): 9.8e-4 per part at v=1.5, 0.105 at v=3. For 67.9 suns and v=1.5: 1e128 J at s=1e-35 m, 1e96 J at s=1e-27 m, against 1.2e49 J in the hole. If the sea can settle, it frees far more than the hole owns: a lean "put in on top" of v > 1 isn't on the books. Once settled the thing is dark and cold; no steady glow from the edge.
 So exclusion cures the growth, not the return and not the bill. And light, gravity's ripples and all other bosons are not cured.

## 5. Three directions, waves that act on each other, a hole that gets bigger
Parts inside, 67.9 suns: r = 200.6 km, r/c = 0.669 ms. N = 2.0e5 m / s in a row, 4.19 N^3 in the ball. s is an input I leave free. Examples: s = 1e-27 m: 2e32 and 3e97; s = 1e-35 m: 2e40 and 3e121.
What N does to the time in one row: only its logarithm. A 250 Hz wave, gentle shape: 166 r/c = 0.11 s (1e-27) or 206 r/c = 0.14 s (1e-35). Steep a little less. So "soon" stays soon: a tenth of a second. Growth: gentle e-fold 10 ms, steep 2 ms, steep fastest 0.2 ms; from one quantum to the whole energy of the hole 184 e-folds of energy = 0.9 s (gentle), 0.19 s (steep). Real holes of this kind are watched for years and longer.

(a) Three directions. Neat round shape with exact roundness: each direction pattern is its own row, nothing changes. But no net of standing parts is round for short waves, and the way back is all in short waves (k* ~ 1). So the returning wave is spread over cross patterns: up to ~N^2 of them, while only (27/4)(w r/c)^2 ~ 7 of them can leave at 250 Hz. Mean stay = 2 pi x (levels per unit rate)/(ways out). Levels: 0.045 per part per unit rate at v=1.5 for each sign (0.0043 at 1.05, 0.21 at 3; counted by random draws). Gives ~ 0.3 N^2 r/c ~ 1e61 s (s=1e-27) to 1e77 s (1e-35) for electrons. For bosons with v > 1 the - levels count with a minus sign in this rule and nearly cancel the + ones at small w, so there the sum promises nothing: a sign of growth, not of keeping. So three directions CAN turn "soon" into "never seen" without any loss and without waves acting on each other. This is the best way out for "comes back soon", and the claim, being one-dimensional, overlooks it. [idea sure 80%, number good to a few powers of ten; hangs on real spreading, only a share ~7/N^2 coming straight back]
 The price: + and - waves of the same w now sit together for a long time in the same dense set of levels. For bosons any mixing of the two gives growth, so a long stay makes the boil worse. For electrons no price of that kind.
(b) Acting on each other. One pass is 2e32-2e40 parts, so a chance of 1e-32 to 1e-40 per part is enough to hit once; short waves (k* ~ 1) meet at energies ~ hbar c/s. So ash is easy. But with v > 1 there is no lowest state to settle to: "heat" there means ever more + and - at zero total cost, and the + part leaves. Ash with v > 1 = a bright hole, not a dark one. With v <= 1 ash is fine: energy stays above 0, splits to many slow waves, and slower waves crawl out later and have less chance to be aimed outward.
(c) Energy that makes the hole bigger. On standing parts the edge moves over more parts; time grows in proportion to r, 0.1 s -> 0.1 s (1 + dE/E). Doesn't make late out of soon. But it does supply the missing payer: growing and pair-making take the energy out of the lean, so v > 1 drains itself until v <= 1. That makes "v = 1 and no more" a natural resting point, not a tuned one. [guess, 50%]

## 6. Verdict
CLOSED: neat standing rows, finite number inside, links of finite reach, no loss, free waves, v > 1 over more than ~N^(1/3) parts. Three separate reasons: everything returns within ~0.1 s; bosons have growing levels (e-fold <= 10 ms); no lowest state. Any one is enough. [95%]
Not cured by: another ending, a wall, a standing resistor (worse), another laying (same or far worse), more parts (log only), gentler slope (slower growth, still a few crossing times), exclusion (cures growth only).

OPEN WITH CONDITIONS. Any ONE of A, B, C:
 A. THE LEAN STOPS AT 1. v <= 1 everywhere, = 1 (or a hair under) through the inside. Then there's a lowest state, zero growing levels (tested flat 1.00, 0.98, and falling to 0), no pairs from nothing. Long waves crawl out at pace 1.5 w^(2/3): time inside = r/(1.5 c (w s/c)^(2/3)). Tested: w=0.002: 8433 against 8400 by formula; |R| = 1. For 67.9 suns, 250 Hz: 5e10 yr (s=1e-27) or 1e16 yr (s=1e-35). Condition: 1 - v under ~(w s/c)^(2/3) and, to beat the sky's age, r/(c(1-v)) > 4e17 s, i.e. 1 - v < 1.5e-21 on average over the inside.
   It isn't enough alone in ONE row: quicker waves come back sooner: visible light 300 yr / 7e7 yr, an electron at rest 0.08 yr / 1.6e4 yr, a proton 4 hours / 108 yr (s=1e-27 / 1e-35). So A also needs spreading in three directions, or waves that act on each other (a proton turned into very many slow waves). With v <= 1 both are harmless.
   Three directions with v = 1 and thorough spreading: levels per part below w = 0.0304 w^(5/3) (checked by random draws: 3.06e-7 against 3.04e-7 at w=1e-3), so mean stay = 0.2 (r/c)(w s/c)^(-4/3): proton 5e3 yr (s=1e-27) or 2e14 yr (1e-35); electron 1e8 / 5e18 yr; visible light 2e15 / 9e25 yr. All levels are + energy, so no cancelling. Protons stay longer than the sky's age for s under about 2e-32 m (a condition for keeping them, not a size for s); for coarser nets the waves must also act on each other. It hangs on the wave being truly spread. Who pays: nobody; energy in = energy stored = energy out, later.
 B. THE INSIDE DOESN'T END OR DOESN'T STAND. Endless row inside (v > 1 flat, no inner edge): a second way out, no trapped - waves, so no growth; needs a row > c x 4e17 s long, ~8e25 m = 8e60 parts at s=1e-35 m, against 2e5 m; and the short waves coming up from inside must arrive empty. Or parts that fall in with the stream, are made outside and unmade at the middle: then own rate counts, the vacuum is safe, waves can stay inside. But then it is not "rows that stand still".
 C. SOMETHING INSIDE THAT RUBS AGAINST THE STREAM. A loss that goes with pi (motion as felt riding with the stream), not with phi-dot (motion of the standing part). Tested, loss g(1-x/150)^2 on parts 0-150:
   | shape | rubs on | g | growing | share of energy back at w = .01 / .1 / .5 |
   | steep | stream | 0.5 | 0 | 1e-9 / 4e-9 / 9e-9 |
   | steep | stream | 0.1 | 0 | 0.01 / 0.10 / 0.07 |
   | steep | stream | 0.03 | 17 | 1.6 / 5.6 / 0.7 (more than went in) |
   | gentle | stream | 0.5 | 0 | 5e-10 / 2e-10 / 9e-10 |
   | gentle | stream | 0.03 | 0 | 0.00 / 0.02 / 0.06 |
   | gentle | stream | 0.01 | 0 | 0.13 / 0.29 / 0.39 |
   | steep | parts | 0.1 | 48, fastest 0.116 (7x faster than with no loss) | - |
   | gentle | parts | 0.1 | 31, fastest 0.0042 (12x faster) | - |
   So v > 1 on standing parts IS a good dark hole for free waves if the parts have a store that rubs on the stream. Needed strength g x N about 2 (gentle) to 6-20 (steep), i.e. a chance of only ~1e-39 per part per tick for N = 2e40. This is my strongest way out for v > 1.
   Books: a + wave gives the store energy; a - wave TAKES energy from the store. So the store too has no lowest state (it leans along). It must hold everything that ever fell in, hand out none of the short +-k* waves, and must not make "n waves from nothing" (4c: chance under 1e-143). Waves that act on each other would be such a store only if their hits keep the own rate; on standing parts that is true for long waves (sin k = k) and false for short ones. So it is a real demand on new physics, not a free gift.
 And for exclusion-only worlds: v > 1 with three-direction spreading is open for electrons, but the sea's bill (1e96-1e128 J) has to be written off, and light is not such a wave.

If a lean above 1 is kept, C is the only route I found for free bosons on finite standing rows.

What would change my mind: a finite-reach laying with v > 1, only real levels and no negative directions (I say impossible: for long waves alone (1-v)k > 0 fails); or a proof that growth saturates at tiny height (waves that push back on v only) - then v > 1 with a little steady boil might live; I'd expect it to settle at v = 1, case A.

Least sure: size of three-direction spreading (80/20 that it's strong), whether A comes about by itself (50%), numbers for ash.

## 7. Read afterwards (6 fetches, all through the fetch tool's summarizer; none read in full by me)
 - Jacobson & Mattingly, Hawking radiation on a falling lattice, hep-th/9908099 (summary): on a static lattice the clock rate is kept, outgoing waves come from ingoing ones of the same rate, no Hawking glow, and the starting vacuum becomes singular at the edge; so they let the lattice fall. Agrees with sections 1 and 4 and with way out B.
 - Corley & Jacobson, Black hole lasers, hep-th/9806203 (paraphrase of the abstract): with an inner and an outer edge and short waves that outrun long ones, the negative partners go back to the outer edge; growth for bosons, damping for fermions. Agrees with sections 3 and 4.
 - Horizon physics of tilted Weyl cones on a lattice, 2206.04138 (summary): on standing lattices finite-rate packets bounce at or pass the edge. No conflict seen; not checked in detail.
 - Abedi, Dykaar, Afshordi, 1612.00266 (summary): delay about 8M log(M/l_p), 0.2925 s for GW150914 (67.8 suns, spin 0.68). Theirs counts the slow stretch at the edge twice (in and out), mine once (only the way out is slow): about 0.12 s for that part, without spin. Consistent.
 - 2301.00025 (abstract, summarized): 47 mergers, no significant echoes; common echo size A < 0.4 (90%) where that author's model wants about 1. 2112.06861 (abstract only): no evidence of post-merger echoes. So "all back within 0.1-0.2 s" is already disfavored for gravity's ripples, though those searches were built for other echo shapes, and three-direction spreading would hide the return.
 From memory, not read: work on filling the inside sea of a tilted-cone material (dark once settled).

## 8. Checks and weak spots
 - Growing-level list, steep: 48 found by polishing, 48.00 by the contour count. For gentle 1.5 the contour was too coarse (25.00, phase step 3.1, not to be trusted); the 31 come from polishing alone and match the 61 negative directions (30 pairs + 1 pure growth).
 - Where the table says "above 1e-6" smaller ones were not listed. Steep family: cut at 2e-5 (ends at 150-197: 1e-6).
 - Strips of rows: absorber only, not polished; small (12 rows). Sink table: growing levels from absorber too.
 - Endless inside (B), falling parts (B), self-draining to v = 1 (5c), three-direction stays: by head or by counting, not by solving a net.
 - Program time about 9 minutes in all; one run (sumrule, first try) hit its 110 s limit and was redone smaller.
