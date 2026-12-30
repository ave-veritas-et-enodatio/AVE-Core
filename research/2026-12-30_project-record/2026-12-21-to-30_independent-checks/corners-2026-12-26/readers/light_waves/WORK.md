# Q3 by waves on whole foams (light_waves)

Units: p = 1 (pair strength of a bare half on one seam), lengths in Kelvin's cubic side a, seam s = a/(2 sqrt2),
light hbar c = 4/3 p s = 0.4714 p a.

## 0. The table as I read it
Places (V,v): charge in voxel V, half at a corner v of V. Two spin states, thing and opposite. All seams open, X = 1. The minus in place.
Levels = singular values of q(k) = H(k) + S(k), H = P - r A - u B, with
  A: half steps along one of the three seams of V at v, charge stays (strength r)
  B: charge steps through one of the three walls of V at v, half stays (strength u)
  S: pairs. S turns its sign when thing and opposite change places, so S^+ = -S.
     p1: on a seam of V, both charges in V, sigma.n, n along the seam
     p2: on a seam, charges in two different voxels round that seam, sigma.n, n along the seam
     p3: both halves at one corner v, charges in two voxels V, V' that share a wall there, sigma.m, m from V to V' (no footprint)
Bare half: 6 corners in the primitive cell, four seams, q = P - r T + sigma.n pairs. Bare charge: one place a voxel, 14 walls, no spin, it shares places.

## 1. What I expect (written 26 Dec 2026, before any run)
E1. Steps alone: the wave alike at every place is a state, price 3r + 3u, on any foam (each place has 3 + 3 ways).
E2. Pairs in one voxel spoil that: the three seams of V at v have directions that add up to minus the fourth, not to nought. The note's section 4
    ("one price for the whole foam") counted steps only, so I expect its line Q1879 to FAIL for the charged thing if pairs are made with sigma.n
    in one voxel, and to hold for the bare half on Kelvin (four directions add to nought).
    By hand, two states only: d = P - 3(r+u) obeys d^2 + (r+4u) d + p1^2 = 0. So a light price needs r + 4u > 2 p1, i.e. u over some
    (2 p1 - r)/4 = 0.3 to 0.4 p. Below that NO price makes the thing light.
E3. On Kelvin the speed is alike in all directions for long waves by cubic symmetry (proof). Speed at large u: 3/4 p1 (4/3) s, so p1 = 4/3 p is
    needed for light's speed there, more at small u.
E4. Bare charge: steps u through 14 walls: its fastest wave runs at about 5.2 u a, so u must stay under some 0.09 p, or half that if it is made in
    pairs as strongly as it steps and is light itself. That clashes with E2 by a factor of 3 to 5.
E5. A way out: p1 and p3 together in a fixed proportion. On any Voronoi or Laguerre foam, with p1 going by the area of the triangle of the three
    voxel centres round a seam and p3 by the cotangent weights of the four centres round a corner, the sum at each place is nought exactly. Then
    price 3r + 3u is exact for any u > 0, and the speed for long waves is the same in all directions exactly. On Kelvin only six-sided walls count.
E6. Cap for r of the bare half on Kelvin: 0.7 to 0.95 as the note guesses.
E7. Contact that holds the charge to its half: less than the note's 11 u + r, since charge and half can also part for a while.

## 2. Log
15:06 to 15:24 first sitting: kelvin.py, t1, reduce, k1 to k4, k6, foam.py, t2, t3, d1, d2 (32 voxels) ran to their end. It was cut off while k5 (third family), k7 (part b), d2 (64 voxels)
and d3 were running. 15:26 second sitting: those four are run again from the start, their stubs overwritten. Nothing else is run twice.

## 3. What can be proved (paper)
Notation: place (V,v); n the unit direction of a seam away from v; n4 the seam at v that is NOT of V. A Hermitian steps, S = -S^+ pairs, q = P - steps + S.
P1. ONE PRICE. Let f be the wave alike at every place. Steps give 3r+3u at every place of every foam with four seams a corner. If S f = 0 then q f = (P-3r-3u) f and
    q^+ f = (P-3r-3u) f, so f has the level |P-3r-3u| exactly: price 3r+3u, on any foam, any u >= 0, no matter how disordered.
P2. BALANCE. S f at (V,v) is a sum of directions. Where the four seam directions at v add to nought:
      p1 (3 ways, both charges in V)                                   -> -p1 n4
      p2 (6 ways, two voxels that both lie round the seam)             -> -2 p2 n4
      p4 (6 ways, one charge in the voxel at the seam's far or near end) -> +2 p4 n4
      p5 (1 way, one charge at each end voxel)                         -> +p5 n4
      p3 (both halves at v, charges on two sides of a wall)            -> + c3 p3 n4, c3 = sqrt(8/3) on Kelvin's six-sided walls alone, sqrt(6) for four centres in a regular tetrahedron.
    So S f = 0 needs  p1 + 2 p2 = 2 p4 + p5 + c3 p3.  Pairs with both charges in ONE voxel (p1 alone) can never balance: the miss is p1 at every place.
    All sixteen ways alike balance by themselves (then the pair does not look at the charges at all and the thing inherits the balance of the bare half).
P3. SPEED. If S f = 0, first order in k is exact: E = |f^+ q(k) f| + O(k^2), giving speed (3p1+6p2+6p4+p5)/4 times the bare half's (4/3 p s): p3 does not add to it.
    So light's speed needs 3p1+6p2+6p4+p5 = 4p. Same in all directions on Kelvin (cubic).
P4. FOAMS WITHOUT ORDER, EXACT CASE. On a Voronoi or Laguerre foam let each seam's strength go by the area A of the triangle of the three voxel centres round it.
    Four faces of a closed tetrahedron: sum A n = 0 at every corner. And sum over seams of A l n n^T = (volume) x 1 (divergence theorem, corner to corner).
    So bare half and thing (balanced ways) have one price and a speed alike in all directions EXACTLY, foam by foam.
P5. BOUND ON THE CHARGE'S STEP, p1 alone. Put the wave's phase on the voxel centres: then only the charge's step knows of k, dq/dk = -u dB/dk, one 4x4 block a corner,
    i(x_a-x_b), norm 4 sigma (sigma the spread of the four centres along k). Kelvin: sqrt2 a. No level can run faster than sqrt2 u a, so light's speed needs u >= (sqrt2/3)/sqrt2 = 1/3 p,
    whatever price, r and p1.
P6. A price that is off by d gives the light thing a weight Z d (Z = slope). Levels of a thing that excludes are lengths, never less than nought: a wrong price never makes it cost
    less than nothing, it makes it heavy. A thing that shares places (the bare charge) with pairs of its own runs away below its balance 14(u+D).
P7. IF THE TWO HALVES OF A FOOTPRINT SIMPLY CANCELLED (no sigma.n): the pair amplitude is a plain number, the same seen from both ends of the seam (a sign that turns with the direction would need an
    arrow painted on each seam). Then q is Hermitian, levels are |P - (real spectrum of steps plus pairs)|, even in k to first order: a price still brings the lowest level to nought, but
    E ~ k^2, speed nought for long waves. So the half-turned tie (sigma.n) is what gives waves at light's speed, for the bare half and for the thing alike.
P8. HANDEDNESS. Off balance, the price at which the even level closes is a complex number (det q is complex): its real part can be met by the price, the rest can not. That rest is odd under mirroring
    (sigma_a sigma_b sigma_c gives i a.(b x c)), so it is nought on Kelvin and averages out on a foam that is not handed. On balanced tables it is nought exactly.

## 4. Results, with where each number stands (out/<script>.txt). Units p, light = 4/3 p s = 0.4714 p a.
Tests with known answers: t1 (counts 72/72/144/48/24, S^+ = -S to 1e-16, bare half 4r and speed 1 to 1e-8, levels alike at k, -k and k turned, to 1e-14); t2 (foam code on Kelvin's own points: 6 corners, 14 walls,
seam .44545, area 2.65737 for voxels of volume 1; slopes of area and volume by differences to 1e-8); t3 (foam tables on a Kelvin box against the wave tables, to 5e-14); d5 (Kelvin box again: caps .0784 and .75).

### 4a. Kelvin, pairs with both charges in ONE voxel (p1 alone), the note's own rule
- The wave alike everywhere is NOT a state (even share 0.84 to 0.96 at u = .5 to 1). The price is not 3r+3u: at r=.7512, u=1, p1=1.4938 it is 4.7114, not 5.2536 (k3, k4).
- Edge (k3a, bisected to 1e-6): a light price exists only for u >= u_c: u_c/p1 = .500, .445, .400, .360, .321, .245, .171, .024 at r/p1 = 0, .25, .5, .75, 1, 1.5, 2, 3. By hand (two states) (2 p1 - r)/4: exact at r=0, else low.
- Below the edge, best that ANY price can do over ALL waves (k8, 154 waves x 26 prices, then climbing down): p1=1, r=.7512: least cost 0.713, 0.625, 0.559, 0.317, 0.118 p at u = 0, .0446, .078, .2, .3. p1=4/3: 1.028, .940, .874, .634, .436.
- Light's own speed needs u >= 0.640 p at r=.7512 (.647 at r=.4, .668 at r=0; .633 over all r) (k9). Proved floor: 1/3 p (P5). p1 has to be tuned by hand to 1.58 p there, 1.494 at u=1, 4/3 as u grows.
  With p1 = p the thing never passes 3/4 of light (k9: .58 at u=.4, .669 at u=1, .749 at u=64).
- Where it is light: same speed in all directions for long waves (to 1e-4 in k2); at ka=1 (ks=.35) E/ck = .9942 .9887 .9861 along 100, 110, 111 (u=1). No level outruns light for r .4 to 1 (415 waves, k4: at most 1.0000); at r=0 upper levels do (1.04 to 1.14).
- p1 = p2: same trouble (u_c .32 to .40 of p1+2p2, speed worse: .79 at u=1). Other waves (not alike everywhere) then go light at other prices, slow and unlike in directions (.01 to .26 of light, k2, k8).

### 4b. Kelvin, pairs in balance
- Price 3r+3u to 1e-14 and speed 1.0000 in all directions, for every u from 0 up (k2 last block, k5): p1=4/3 with p3=.6124 p1 on six-sided walls; p1=2/3 with p4=1/3; p1=1/3,p2=1/6,p4=1/3; all sixteen ways 1/4.
- No level outruns light for r from .4 to .75 and any u from 0 to 4 (at r=0 upper levels do: 1.02 at u=0, 1.06 to 1.10 from u=2 on); r=.9: 1.0009 at most; r=1.0: 1.02; r=1.2: 1.11 (k4 B, k5).
- The thing's own inner levels: at k=0, r=.7512: .50, .68, .81 p at u=0, .0446, .078 (p1+p4); all sixteen ways: .44, .62, .75 at k=0 but only .008, .185, .318 elsewhere in the zone, so there the charge must step, u of some .045 or more, or other slow things cost next to nothing.
- How exact the balance must be (k6, r=.7512, p1=4/3): p3 may be 0.75 to 1.245 of the exact value at u=.0446, .70 to 1.30 at u=.078, and a light price still exists; speed then .82 to 1.18, to be retuned.
  In words: the net miss must stay under .33 p (u=.0446) or .40 p (u=.078).
- X below 1 scales seam steps and seam pairs alike but not p3 (no footprint) nor u: the p4 and sixteen-way balances survive that, the p3 balance is thrown off by the same per cent (not worked further).

### 4c. Bare half, bare charge
- Bare half, Kelvin: price 4r, light for every r. Cap r <= 0.7512 (100 direction, long waves; .944 along 110, .984 along 111; whole zone .75 passes, .80 gives 1.007) (k1).
  Foams without order (d5, 12 twists, 32 voxels): fastest wave .97 to 1.02 at r=.75, bends up past r = .9 to 1.0. So the Kelvin cap is the strict one.
- Bare charge, 14 walls alike, steps alone: fastest wave 6.025 u a, so u <= 0.0782 p whatever its price. With pairs of its own as strong as its steps and at balance (then it is light itself): u <= 0.0446. Foams without order: .075 to .083 (d5).
  Its walls go from 11 to 18 a voxel there; price of its lowest state 14.2 to 15.1 u, share of the even wave .99.
- So 4a asks 8 times (0.640/0.0782), or 14 times, what a bare charge may do. Proved part of that clash: 1/3 against .0782, a factor 4.
### 4d. Contact that holds the two (k7)
- Never apart: 14u + 4r - 3u - 3r = 11u + r, the note's count: 1.24 p at u=.0446, 1.61 at .078. If they may part (steps alone, two bodies in full, total wave nought): .527 and .741 p (+-.005, mesh 12, 18, 24 run out as 1/n).
- With the half's sea and pairs of the charge (ladder, one pair at a time, pairs of whole things left out): 2.7 to 3.3 p, and only .47 to .57 of the thing is then a charge WITH its half at a corner. ESTIMATE; the spread .5 to 3.3 p says it is open.
### 4e. Foams without order (own Voronoi, Laguerre of equal volumes, and relaxed; 32 and 64 voxels, three each, 12 for prices)
- Steps alone (d7): price 3r+3u and 4r, places alike to 4e-15, next levels .061 to .078 p at 64 voxels where the box's longest wave asks .070 to .076.
- Balanced AND by area, Voronoi and Laguerre: price 3r+3u, all directions 1.0000, nothing off, to 1e-14 (d2). Relaxed foams are not dual to their centres: there it is off like the alike tables.
- Every seam alike (d2, d7; means of three 64-voxel foams; Kelvin has 3.0048 / 2.4876 / 4.7114):
    bare half        laguerre 2.9962 +- .0004, speed .9745 | relaxed 3.0015 +- .0006, .9930 | voronoi 2.9850 +- .0010, .9489
    p1+p4, u=.078    laguerre 2.4780 +- .0005, speed .9733 | relaxed 2.4845 +- .0006, .9939 | voronoi 2.4669 +- .0009, .9458
    p1 alone, u=1    laguerre 4.7055 +- .0024, speed .9759 | relaxed 4.7118 +- .0021, .9946 | voronoi 4.7215 +- .0052, .9545
  Directions differ (max-min over mean) by .009 to .040 at 64 voxels in laguerre and relaxed, .015 to .066 in voronoi (32 voxels: up to .087): a small sample's own shape, falls with the box.
  Thing against bare half on the same foam: speeds differ by -.4 to +.6 per cent. So electron and bare half do NOT run exactly alike there unless pairs go by area.
- Price scatter from foam to foam taken to fall as 1/sqrt(voxels) (12 foams of 32; from 32 to 64 voxels it falls by 1 to 3 on three samples, so this law is ASSUMED): .0034 to .0075 p times 1/sqrt(voxels) for p1+p4, .026 for p1 alone (d3). Over a cube of the electron's Compton length (2e48 voxels) that would be 2e-26 p or less against its weight of 4.6e-17 p. ONE price does serve on a foam alike in kind.
  But the price goes with the KIND of foam (up to .018 p between the three): where the foam's disorder changes, an alike table gives weight. Only exact balance is free of that.
- The part that no price cancels (P8): 1e-5 to 7e-4 p in these boxes (1e-3 for p1+p3 alike), smaller in the bigger boxes on the whole.
- Momentum: waves at ks=.05, .15, .30 on 64 voxels (d4): share of the plain wave .99, .98, .93 for p1+p4 alike at u=.0446 (.99, .99, .95 at .078) and .999, .994, .975 by area; bare half .991 or more; p1 alone .875 to .88 plain (its own inner mix), .99 of its rest state carried along.
  The box's first shell itself (kG s = .7 at 64 voxels, .93 p) lies above the thing's inner levels when u is small, so that test (kept .2 to .7) says nothing about long waves.
- Below the edge without order (d3b, p1 alone, p1=4/3): real price down to u=.55, complex at .50 (.25i), and the lowest level can not be brought under .024 (.50), .12 (.45), .22 (.40), .41 p (.30). Same edge as Kelvin (.519).
- Sixteen ways alike, 32 voxels (d6): price 2.4785 to 2.4843 at u=.078 (3r+3u = 2.4876), speed within .2 per cent of the bare half's. p1+p3 all walls alike: price .05 to .07 under 3r+3u, speed 1.00 to 1.02.

## 5. Against what I expected
E1 right. E2 right in kind; the edge by hand is low by up to a third. E3 right. E4: the bare charge's cap is .078, not .09. The clash is 8, not 3 to 5. E5 right, and more ways exist (p4, sixteen ways). E6 right, .751. E7 right for steps alone, wrong way round (more, not less) in the ladder estimate.

## 6. How to run it again (OMP_NUM_THREADS=1; each under 15 minutes on a quiet machine)
kelvin.py, reduce.py, foam.py, d1_waves.py hold the tables. t1_checks, t2_foam, t3_net: tests. reduce, k1_bare, k2_price, k3_threshold, k4_short, k6_window, k7_contact, k9_least_u: Kelvin. k5_p4 (all; then "k5_p4.py 2" for
the third set of ways: its last line, u=1, was not reached). k8_floor (first two sets; then "k8_floor.py 2 4": p1=p2=1/3 at u=.7 and part (c) not reached; (c) is covered by k3b). foam.py makes foams/. d2_run.py 32, then
d2_run.py 64 laguerre|relaxed|voronoi. d3_patches, d3b_edge, d4_twist.py 64 laguerre (three foams, last two tables of the third not reached) and 64 relaxed (first foam and most of the second), d5_bare, d6_ways.py 32, d7_steps.
d2_32 was run before d2_run.py took the kind as an argument; nothing else in it changed. Outputs carry the script's name in out/. Runs that stop early were cut at the 15-minute limit or by me at the end; every line that is quoted above was printed in full.
