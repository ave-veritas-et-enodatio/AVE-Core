# Challenge to light_waves (Q3 by waves on whole foams), 26 Dec 2026

Own code. `net.py` builds any foam from the lower hull of lifted points; a place = (corner, one of its four voxels); the wave's phase sits on the corner (theirs: on the voxel centre). Units p = 1, light = 4/3 p s.
r = half's step, u = charge's step, p1 p2 p4 p5 p3 pair ways as in their sheet, j2 j4 = JOINT steps (half along a seam while the charge changes voxel; crossed partners of p2, p4).

## Verdict: upheld with corrections
The tables, the edge, the clash and the balance are right. Wrong or too wide: five points (A to E). One way out was not seen (F).

A. **"If the halves simply cancelled, a price still brings the lowest level to nought, E ~ k^2" (their P7) is wrong.** In full Fock space (3 corners, 4,096 states, c2) the pair table then enters as i times a Hermitian one:
   levels sqrt((P - r t)^2 + (p t)^2), t the plain sum over seams (-4..4). No price but nought closes anything: least level over all waves 0.80 |P| at r = .7512; at P = 4r the wave alike everywhere costs 4 p. Same end (no light thing), other reason, and worse. The half-turned tie gives sv(h + S) exactly, so their main table is right.
B. **Headline 0.34 p should be 0.359 p** (r=.7512, p1=p; .519 p at p1=4/3). Their own table has .36.
C. **"Neighbouring voxels, all sixteen ways alike" is not what it says.** p5 puts the charges in voxels sqrt2 a apart, with no wall in common. The 15 ways left (one voxel or one wall between) do NOT balance: miss = one way's strength. 4/15 p each: light price from u = .0135 p, but speed .643 (u=.0446), .749 (.078);
   with the strength set free .644 and .813. Light's speed asks u >= 0.115 p, over the bare charge's .078 (c7, c15).
D. **Contact "11u + r = 1.24 p at u = .0446" counts the charge's price without its own pairs**, yet u = .0446 is the cap for a charge WITH pairs as strong as its steps, whose price is 28u. Never apart: 25u + r = 1.866 p. (1.609 p at .078, no pairs, stands.)
E. **Foams without order.** (1) "price shifts by up to 0.02 p" is for their smoothed foams: Voronoi of points thrown not nearer than .72, not smoothed: bare half 2.968 (-.037), thing p1+p4 at u=.078 2.450 to 2.453 (-.035 to -.038), speed .91 to .93 (c10).
   (2) "the lowest level can not be brought under .41 p (u=.3)" was looked for near the even wave's price only (+-.1 p). Over ALL prices one-voxel pairs do get levels of 2e-4 to 8e-3 p at prices of -.5 to -1.3 p, for u = .0446 to .2 (12 voxels, c12); even one voxel alone does (c11). They sit in place (slope at most 4 sigma u), so no light wave. On Kelvin nothing like it exists.
   Prices over 1.2 p: .44 to .51 p at u .0446/.078, as they say in kind.
F. **A way out they did not see: keep the note's pairs (both charges in ONE voxel) and let half and charge also step together.** j2 = j4 = .20 p, r = .7512: light, at light's own speed, for u = 0 (p1 = 1.573, price 3.479), .0446 (1.558, 3.811), .078 (1.549, 4.005).
   Nothing outruns light at u = 0 and .0446 (4,000 waves with exact slopes, then climbing, c14), other levels 3.0 to 3.4 p up. Window at r=.7512: j about .19 to .20 (.21 gives 1.02); wider at smaller r (.20 to .25 at r=.5, the .25 by random search only).
   So "not with the note's own pair rule" holds only if half and charge never step together. The sheet's picture has no joint step, but the neighbouring-voxel pairs of their way out are the same move with one line turned round. If those are allowed, joint steps are too, and then their price is not 3r+3u but 3r+3u+6 j2+6 j4+j5 (still exact);
   with j4 = .25 p beside p1+p4 at r=.7512 some level runs at 1.043 of light, so r or j must go down (r=.5, j4=.17: 1.0000).
   On smoothed foams (32 voxels, two) the same numbers give prices 3.930, 3.883 and speeds .917 to .987: price differs between foams, as in all unbalanced cases. Balance keeps that advantage.

## Made stronger
- "No price below the edge" was a search, now PROVED for small u: at u=0 no wave number enters, one voxel's floor is .7125 p (p1=p; scan in P, step .001, 1-Lipschitz), |B| = 3 exactly. So no light level at any wave and price for u < .2375 p (p1=4/3: .3424). Floor >= .579 (.0446), .478 p (.078). (c4) Kelvin only: a voxel of a foam without order can have a floor of nought, see E.
- Light's speed ALIKE IN ALL DIRECTIONS asks u >= sqrt(2/15) p = .365 p (along 111 each corner's four centres spread alike), not only 1/3. Their computed .640 confirmed.
- 1/sqrt(voxels), which they assumed: bare half, unsmoothed Voronoi, 32 to 512 voxels (12, 12, 10, 8, 6 foams): scatter x sqrt n = .020 .031 .015 .016 .015; part off the real line 6.3e-4 to 2.1e-4; spread over directions .056 .039 .031 .017 .017. Fits.

## Confirmed (own number)
u_c .5000 .3593 .3208 .1712 at r = 0, .7512, 1, 2; floors .71296 .62482 .55872 .31676 .11802; u >= .640 (r=.7512), .667 (r=0); p1 = 1.583; price 4.7114, share .882; speed at p1=p under 3/4 (.7485 at u=64); ks=.35: .9942 .9886 .9861.
Bare half: price 4r, caps .7512 .9436 .9841. Bare charge 6.0249 u a, u <= .07824; with own pairs D=u: .04454 (their .0446 is a hair over).
Balance rule, price 3r+3u, speed 1.0000, next levels .501 .675 .806 (p1+p4). Nothing outruns light at r = .7512. Area rule exact on own Voronoi and Laguerre foams (6 of 32 voxels, speeds 1.0000, prices to 5 places).
Steps-alone contact .5283 and .7429. Window .3335 and .4044 p.

## Not to be read out of their numbers
Balanced p1+p4 falls behind light sooner than the p3 case they quote: at ks=.35 .945 to .949 (u=.0446), .960 to .967 (.078); sixteen ways .882 to .903, .927 to .944. Spread over directions there: p1+p4 .004 to .007, but sixteen ways .024 (u=.0446) and .019 (.078),
so their 'Q1880 holds on Kelvin, under 1 in 100 at ks=.35' fails for the sixteen ways alike.
p3 balance asks .61 to .82 p for a pair made at one corner through a wall, 8 to 18 times what the bare charge may have in steps or pairs through walls (.0446 to .078). By the measure they use against p1 alone, p3 at that size (.0446 to .078) only moves the edge from .359 to .325 to .299.

## Not checked
Ladder estimate of the contact (2.7 to 3.3 p), momentum table, relaxed foams, 64-voxel means, r other than .7512 for the outrunning of balanced pairs. Mixing of thing, bare half and bare charge is worked by nobody.

Scripts c1..c15, outputs in out/. c10 "size" was complete for one kind of foam and then stopped by me; c13's third foam was cut by the time limit.
